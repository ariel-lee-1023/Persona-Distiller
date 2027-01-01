#!/usr/bin/env python3
"""Optional cluster-module diagnostic estimate (Stage 4).

This legacy calibration estimates space from retained constructs and evidence.
It does not set the final allocation or an acceptance limit for `clusters/*.md`.
Record that allocation separately from the arguments, necessary cases, conditions
and exceptions in sources actually read. Saturating count terms limit only this
estimate; they do not limit the source-supported content a module may retain.

    supply = 600
           +  90 * min(n_apparatus,    12)
           +  90 * min(n_moves,        12)
           +  85 * min(n_applications,  8)
           +  30 * min(n_fragments,    24)
           +  80 +  15 * min(n_siblings, 9)
           + 400 * sqrt(words / words_firsthand)

    budget = max(1800, supply)

Module length tracks conceptual density, not word count: across the calibration
set, length correlated +0.82 with retained fragments and +0.70 with the cluster's
own constructs, but only +0.30 with cluster word count. The mass term is a damped
corrective, never the driver.

The flags are editorial review signals, not automatic rejection or splitting:

  FLOOR  supply < 1800 -- inspect whether the material needs its own module,
         belongs with a sibling, or is episodic evidence. Do not pad.
  RECUT  n_apparatus > 12 or n_moves > 12 -- inspect whether distinct periods,
         domains or registers justify a new cut. Count overflow is not proof.
  SPLIT_IN_MODULE  the same overflow, but registers > 1 and shared_domain is true.
         Consider an internal register split if the source supports it.

Never delete necessary evidence just to match the estimate or a review flag.

Registers cost 220 tokens for each register after the first, capped at three. The
cost pays for the declared split, no-pooling fence, and duplicated style guidance.
Coefficients can be loaded from a JSON file and emitted as JSON so a run's exact
calibration can be recorded in its provenance ledger.

Stdlib only. Reads a JSON spec (see --example), or takes one cluster on the
command line. Writes a `cluster_budgets` array shaped for scores.json with
--json.

Calibration: ten modules, one 630k-word corpus. Mean error 3.8%, max 6.0%
against hand-written lengths. These are historical calibration observations,
not a universal sizing rule; record realised sizes for future recalibration.
"""

import argparse
import json
import math
import sys

FIXED_FRAME = 600
PROHIB_BASE = 80
PER_SIBLING = 15
MASS_COEF = 400
FLOOR = 1800

# name -> (unit price, cap)
TERMS = {
    "apparatus": (90, 12),
    "moves": (90, 12),
    "applications": (85, 8),
    "fragments": (30, 24),
}
SIBLING_CAP = 9
RECUT_TERMS = ("apparatus", "moves")
REGISTER_PRICE = 220
REGISTER_CAP = 3

EXAMPLE = {
    "words_firsthand": 630298,
    "clusters": [
        {
            "cluster_id": "c01",
            "words": 79282,
            "apparatus": 10,
            "moves": 9,
            "applications": 7,
            "fragments": 24,
        },
        {
            "cluster_id": "c02",
            "words": 55861,
            "apparatus": 5,
            "moves": 9,
            "applications": 6,
            "fragments": 14,
        },
        {
            "cluster_id": "c12",
            "words": 25212,
            "apparatus": 3,
            "moves": 2,
            "applications": 2,
            "fragments": 4,
        },
    ],
}


def coefficient_set():
    """Return the active, JSON-shaped calibration constants."""
    return {
        "FIXED_FRAME": FIXED_FRAME, "PROHIB_BASE": PROHIB_BASE,
        "PER_SIBLING": PER_SIBLING, "MASS_COEF": MASS_COEF,
        "FLOOR": FLOOR, "SIBLING_CAP": SIBLING_CAP,
        "REGISTER_PRICE": REGISTER_PRICE, "REGISTER_CAP": REGISTER_CAP,
        "TERMS": {name: {"price": price, "cap": cap} for name, (price, cap) in TERMS.items()},
    }


def apply_coefficients(path):
    """Override recognised module constants and return the source label."""
    global FIXED_FRAME, PROHIB_BASE, PER_SIBLING, MASS_COEF, FLOOR, SIBLING_CAP
    global REGISTER_PRICE, REGISTER_CAP, TERMS
    with open(path, encoding="utf-8") as fh:
        values = json.load(fh)
    if not isinstance(values, dict):
        raise ValueError("coefficient file must contain a JSON object")
    if "CEILING" in values:
        raise ValueError("CEILING has been removed; delete this key and record the final "
                         "module allocation from source content separately")
    scalar_names = ("FIXED_FRAME", "PROHIB_BASE", "PER_SIBLING", "MASS_COEF", "FLOOR",
                    "SIBLING_CAP", "REGISTER_PRICE", "REGISTER_CAP")
    overridden = []
    for name in scalar_names:
        if name in values:
            value = values[name]
            if not isinstance(value, (int, float)):
                raise ValueError("%s must be numeric" % name)
            globals()[name] = value
            overridden.append(name)
    if "TERMS" in values:
        raw_terms = values["TERMS"]
        if not isinstance(raw_terms, dict):
            raise ValueError("TERMS must be an object")
        updated = dict(TERMS)
        for name, value in raw_terms.items():
            if name not in updated:
                raise ValueError("unknown TERMS entry: %s" % name)
            if isinstance(value, dict):
                price, cap = value.get("price"), value.get("cap")
            elif isinstance(value, (list, tuple)) and len(value) == 2:
                price, cap = value
            else:
                raise ValueError("TERMS.%s must be {price, cap} or [price, cap]" % name)
            if not isinstance(price, (int, float)) or not isinstance(cap, (int, float)):
                raise ValueError("TERMS.%s price and cap must be numeric" % name)
            updated[name] = (price, int(cap))
            overridden.append("TERMS.%s" % name)
        TERMS = updated
    return path, overridden


def compute(counts, words, words_firsthand, n_siblings, registers=1):
    """Return an uncapped diagnostic budget and editorial review flags."""
    registers = min(max(int(registers), 1), int(REGISTER_CAP))
    breakdown = {"fixed_frame": FIXED_FRAME}
    supply = FIXED_FRAME

    for name, (price, cap) in TERMS.items():
        n = int(counts.get(name, 0))
        if n < 0:
            raise ValueError("%s cannot be negative" % name)
        part = price * min(n, cap)
        breakdown[name] = part
        supply += part

    sib = PROHIB_BASE + PER_SIBLING * min(int(n_siblings), SIBLING_CAP)
    breakdown["prohibitions"] = sib
    supply += sib

    if words_firsthand <= 0:
        raise ValueError("words_firsthand must be positive")
    share = max(0.0, words) / words_firsthand
    mass = round(MASS_COEF * math.sqrt(share))
    breakdown["mass"] = mass
    supply += mass

    register_cost = REGISTER_PRICE * max(registers - 1, 0)
    breakdown["registers"] = register_cost
    supply += register_cost

    supply = round(supply)
    budget = max(FLOOR, supply)
    floor_triggered = supply < FLOOR
    recut = any(int(counts.get(t, 0)) > TERMS[t][1] for t in RECUT_TERMS)
    return supply, budget, breakdown, floor_triggered, recut, registers


def load_spec(path):
    with open(path, encoding="utf-8") as fh:
        spec = json.load(fh)
    clusters = spec.get("clusters")
    if not isinstance(clusters, list) or not clusters:
        raise SystemExit("spec needs a non-empty 'clusters' array (see --example)")
    total = spec.get("words_firsthand")
    if not total:
        total = sum(c.get("words", 0) for c in clusters)
        if not total:
            raise SystemExit("spec needs 'words_firsthand', or per-cluster 'words'")
    return clusters, total


def main():
    ap = argparse.ArgumentParser(
        description="Optional cluster-module diagnostic estimate. Formula and counting rules: references/scoring.md",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="The estimate and flags do not set a module's final size or acceptance.\n"
        "Allocate from arguments, cases and conditions in sources actually read;\n"
        "record the allocation separately. Do not pad or delete evidence to fit the estimate.",
    )
    ap.add_argument("spec", nargs="?", help="JSON spec file; omit to use --single")
    ap.add_argument("--single", action="store_true", help="score one cluster from the flags below")
    ap.add_argument("--apparatus", type=int, default=0)
    ap.add_argument("--moves", type=int, default=0)
    ap.add_argument("--applications", type=int, default=0)
    ap.add_argument("--fragments", type=int, default=0)
    ap.add_argument("--siblings", type=int, default=0, help="other clusters that also get a module")
    ap.add_argument("--words", type=int, default=0, help="this cluster's words")
    ap.add_argument("--words-firsthand", type=int, default=0, help="total firsthand words")
    ap.add_argument("--registers", type=int, default=None, help="incommensurable registers in this module (default 1; capped at 3)")
    ap.add_argument("--shared-domain", action="store_true", help="topic domain is shared, allowing SPLIT_IN_MODULE on overflow")
    ap.add_argument("--coefficients", help="JSON file overriding calibration constants")
    ap.add_argument("--emit-coefficients", action="store_true", help="print the active calibration constants as JSON")
    ap.add_argument("--json", metavar="OUT", help="write diagnostic estimates as a scores.json 'cluster_budgets' array")
    ap.add_argument("--example", action="store_true", help="print an example spec and exit")
    args = ap.parse_args()

    coefficients_source = "defaults"
    coefficient_overrides = []
    if args.coefficients:
        try:
            coefficients_source, coefficient_overrides = apply_coefficients(args.coefficients)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            ap.error(str(exc))
    if args.emit_coefficients:
        print(json.dumps(coefficient_set(), indent=2, sort_keys=True))
        if not args.example and not args.single and not args.spec:
            return 0

    if args.example:
        print(json.dumps(EXAMPLE, indent=2))
        return 0

    if args.single:
        if not args.words_firsthand:
            ap.error("--single needs --words-firsthand")
        clusters = [
            {
                "cluster_id": "single",
                "words": args.words,
                "apparatus": args.apparatus,
                "moves": args.moves,
                "applications": args.applications,
                "fragments": args.fragments,
                "siblings": args.siblings,
                "registers": args.registers if args.registers is not None else 1,
                "shared_domain": args.shared_domain,
            }
        ]
        total = args.words_firsthand
    elif args.spec:
        clusters, total = load_spec(args.spec)
    else:
        ap.error("give a spec file, or --single with the count flags (or --example)")

    rows = []
    for c in clusters:
        cid = c.get("cluster_id") or c.get("id") or "?"
        # default: every other cluster in the spec is a sibling
        n_sib = c.get("siblings", len(clusters) - 1)
        requested_registers = args.registers if args.registers is not None else c.get("registers", 1)
        try:
            supply, budget, breakdown, floored, recut, registers = compute(
                c, c.get("words", 0), total, n_sib, requested_registers)
        except (TypeError, ValueError) as exc:
            ap.error("%s: %s" % (cid, exc))
        shared_domain = args.shared_domain or bool(c.get("shared_domain", False))
        split_in_module = recut and registers > 1 and shared_domain
        verdict = "SPLIT_IN_MODULE" if split_in_module else ("RECUT" if recut else ("FLOOR" if floored else "OK"))
        rows.append(
            {
                "cluster_id": cid,
                "supply": supply,
                "budget": budget,
                "counts": {
                    "apparatus": int(c.get("apparatus", 0)),
                    "moves": int(c.get("moves", 0)),
                    "applications": int(c.get("applications", 0)),
                    "fragments": int(c.get("fragments", 0)),
                    "siblings": int(n_sib),
                    "registers": registers,
                },
                "words": int(c.get("words", 0)),
                "words_firsthand": int(total),
                "floor_triggered": floored,
                "recut_flagged": recut,
                "split_in_module_flagged": split_in_module,
                "shared_domain": shared_domain,
                "verdict": verdict,
                "coefficients_source": coefficients_source,
                "_breakdown": breakdown,
            }
        )

    width = max(len(r["cluster_id"]) for r in rows)
    width = max(width, 7)
    print("Diagnostic estimates only; allocate final module size separately from read source content.")
    print("%-*s %8s %8s %16s   %s" % (width, "cluster", "supply", "budget", "verdict", "breakdown"))
    print("coefficients source: %s" % coefficients_source)
    if coefficient_overrides:
        print("constants from file: %s" % ", ".join(coefficient_overrides))
    for r in rows:
        b = r["_breakdown"]
        parts = "frame %d + app %d + mov %d + apl %d + frg %d + prh %d + mass %d + reg %d" % (
            b["fixed_frame"], b["apparatus"], b["moves"], b["applications"],
            b["fragments"], b["prohibitions"], b["mass"], b["registers"],
        )
        print("%-*s %8d %8d %16s   %s" % (width, r["cluster_id"], r["supply"], r["budget"], r["verdict"], parts))

    floored = [r for r in rows if r["floor_triggered"]]
    recut = [r for r in rows if r["recut_flagged"] and not r["split_in_module_flagged"]]
    split_in_module = [r for r in rows if r["split_in_module_flagged"]]
    if floored or recut or split_in_module:
        print()
    for r in floored:
        print(
            "FLOOR  %s: supply %d < %d. Review whether a separate module is useful.\n"
            "       A sibling subsection or episodic evidence may fit the source better.\n"
            "       This flag does not reject a module; do not pad to the estimate."
            % (r["cluster_id"], r["supply"], FLOOR)
        )
    for r in split_in_module:
        over = [
            "%s=%d (cap %d)" % (t, r["counts"][t], TERMS[t][1])
            for t in RECUT_TERMS if r["counts"][t] > TERMS[t][1]
        ]
        print(
            "SPLIT_IN_MODULE  %s: %s. The supplied metadata identifies %d registers.\n"
            "                 Consider an internal split with separate style guidance and\n"
            "                 a no-pooling header if the source supports that distinction."
            % (r["cluster_id"], "; ".join(over), r["counts"]["registers"])
        )
    for r in recut:
        over = [
            "%s=%d (cap %d)" % (t, r["counts"][t], TERMS[t][1])
            for t in RECUT_TERMS
            if r["counts"][t] > TERMS[t][1]
        ]
        print(
            "RECUT  %s: %s. Review periods, domains and registers before choosing a split.\n"
            "       Count overflow alone does not establish a boundary. Do not delete\n"
            "       necessary evidence to fit the diagnostic estimate."
            % (r["cluster_id"], "; ".join(over))
        )

    ids = {r["cluster_id"] for r in rows}
    if len(rows) > 1 and ("?" in ids or len(ids) != len(rows)):
        print("\nCombined estimate omitted. Supply distinct cluster IDs to compare two topics.")
    elif len(rows) > 1:
        first, second = sorted(rows, key=lambda r: r["budget"], reverse=True)[:2]
        print()
        print(
            "Formula-only estimate if the two largest topics can load together:\n"
            f"{first['cluster_id']} ({first['budget']}) + {second['cluster_id']} ({second['budget']})"
            f" = {first['budget'] + second['budget']} estimated topic tokens.\n"
            "Count the core and both standing indexes once. Measure the actual files selected for each case."
        )

    if args.json:
        out = [{k: v for k, v in r.items() if k != "_breakdown"} for r in rows]
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(out, fh, indent=2)
            fh.write("\n")
        print("\nwrote %s (%d cluster%s) — paste as scores.json's 'cluster_budgets'"
              % (args.json, len(out), "" if len(out) == 1 else "s"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
