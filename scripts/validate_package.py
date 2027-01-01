#!/usr/bin/env python3
"""
validate_package.py — machine-check the structural safety rails of a package.

A package can read plausibly while still putting ledger material in a runtime
reference, leaving a cluster load-list dead, or exposing implementation language in
the core description. Those are mechanical failures, but a prose-only checklist
makes them easy to miss. This tool checks the mechanical subset consistently and
leaves judgment calls visible as warnings rather than pretending they are solved.

Usage:
    python3 validate_package.py <persona-project-dir> [--json validation.json] [--strict]
        [--headings FILE] [--layout discovery|root] [--require-question-map] [--require-fixed-labels] [--plan PLAN]

Notes:
- Discovery layout remains the default for packaged builds. Explicit --layout root
  checks an existing canonical root SKILL.md/references installation without
  requiring a host discovery alias. An alias, when present, must still be unique,
  point to that root, and match the declared skill name.
- YAML frontmatter uses a deliberately small key: value reader; no YAML dependency
  is required. It is sufficient for the name and description fields this check uses.
- C3 is skipped with a warning unless --headings supplies one required heading
  anchor per line. This is deliberate: cores may be written in the subject's own
  language, so the checker must not impose English headings by default.
- The episodic near-empty size floor is 80 non-whitespace characters. A heading
  containing "why" or "为什么" explains a legitimate small file.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from release_checks import release_checks, runtime_hash
from output_structure import structure_issues
from question_map import format_counts, inspect_questions, review_point
from token_count import count as estimate_tokens
from fixed_profile import INDEXES, ROUTES, inspect_fixed, uses_fixed, check_plan

AUDIT_WORDS = ("token", "budget", "cluster", "probe", "corpus", "distill", "score")
BAN_STRINGS = ("provenance", "episodic.md", "extraction", "holdout", "Stage ",
               "token budget", "composite score", "probe")
IMPERATIVES = {"add", "avoid", "choose", "consider", "do", "ensure", "keep", "make", "note", "prefer",
               "remove", "remember", "use", "write"}
EPISODIC_FLOOR = 80
SCORE_PATTERN = re.compile(
    r"(?:composite|projectibility|cost_refusal|expressive_match|interactional|preoccupation)\s*"
    r"(?:score)?\s*[:=]?\s*[-+]?\d+(?:\.\d+)?", re.I)
CITATION_RE = re.compile(r"\bc\d{2}\b", re.I)
MODULE_UID_RE = re.compile(r"^\s*(?:uid|cluster_id)\s*:\s*(c\d{2})\b", re.I | re.M)


def markdown_files(root):
    for directory, _, names in os.walk(root):
        for name in sorted(names):
            if name.lower().endswith(".md"):
                yield os.path.join(directory, name)


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def rel(path, root):
    return os.path.relpath(path, root).replace(os.sep, "/")


def frontmatter(text):
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        match = re.match(r"^([^:#][^:]*):\s*(.*?)\s*$", line)
        if match:
            key, value = match.groups()
            fields[key.strip()] = value.strip().strip("'\"")
    return None


def first_section_heading(text):
    """Return the first H2-or-deeper section, ignoring a document-title H1."""
    fallback = ""
    for line in text.splitlines():
        match = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match:
            if not fallback:
                fallback = match.group(2).strip()
            if len(match.group(1)) >= 2:
                return match.group(2).strip()
    return fallback


def check(check_id, level, ok, detail):
    return {"check": check_id, "level": level, "ok": bool(ok), "detail": detail}


def resolve_module_ids(module_paths):
    ids = set()
    for path in module_paths:
        name = os.path.splitext(os.path.basename(path))[0].lower()
        match = re.match(r"(c\d{2})\b", name, re.I)
        if match:
            ids.add(match.group(1).lower())
        # A non-prefixed module can declare a UID explicitly. Do not infer IDs
        # from ordinary citations in its body: that would make a dead link appear
        # resolved merely because another module mentioned the same cNN token.
        for token in MODULE_UID_RE.findall(read(path)):
            ids.add(token.lower())
    return ids


def local_targets(text):
    targets = set(re.findall(r"\[[^\]]*\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)", text))
    targets.update(re.findall(r"^\s*\[[^\]]+\]:\s*(<[^>]+>|\S+)", text, re.M))
    targets.update(re.findall(r"`([^`\n]+\.md(?:#[^`\n]*)?)`", text))
    targets.update(re.findall(r"(?<![\w/])references/[\w./%-]+\.md", text))
    resolved = set()
    for target in targets:
        parsed = urlsplit(target.strip('<>'))
        if not parsed.scheme and not parsed.netloc and parsed.path:
            resolved.add(unquote(parsed.path))
    return resolved


def size_advisories(skill_root, standing, questions):
    """Report unusually large complete files independently of validation."""
    notices = []
    points = {path: 6000 for path in standing}
    points[Path(skill_root) / 'SKILL.md'] = 5000
    points.update((path, review_point(read(path))) for path in questions)
    for path, point in points.items():
        if not path.is_file():
            continue
        estimate = estimate_tokens(path)['tokens_est']
        if estimate > point:
            notices.append({'file': rel(path, skill_root), 'tokens_est': estimate, 'review_point': point})
    return notices


def main():
    ap = argparse.ArgumentParser(description="Machine-check a distilled package's structural rules.")
    ap.add_argument("package_dir", help="persona project root")
    ap.add_argument("--layout", choices=("discovery", "root"), default="discovery",
                    help="discovery requires .agents/skills/<name>/; root explicitly checks a canonical root installation")
    ap.add_argument("--json", help="write check artifact here")
    ap.add_argument("--require-question-map", action="store_true",
                    help="require a per-work map and matching routes in either mapped version")
    ap.add_argument("--require-fixed-labels", action="store_true",
                    help="require the fixed voice and framework profile and version 2 work map")
    ap.add_argument("--plan", help="commissioned study only: check a fixed-profile recognition plan's file selection and estimate each case")
    ap.add_argument("--routes", help="JSON mapping of framework/voice roles to existing relative runtime paths")
    ap.add_argument("--structure-revision", type=int, choices=(1, 2), default=2, help="1 explicitly inspects a legacy layout; new validation defaults to 2")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--headings", help="file of required core heading anchors, one per line")
    ap.add_argument("--release", action="store_true", help="commissioned research only: inspect fidelity evidence")
    ap.add_argument("--fidelity", help="fidelity.json alongside split.json and registers.json (requires --release)")
    ap.add_argument("--print-hash", action="store_true", help="print canonical runtime SHA-256 and exit")
    args = ap.parse_args()
    if args.fidelity and not args.release:
        ap.error("--fidelity requires --release")
    root = os.path.abspath(args.package_dir)
    if not os.path.isdir(root):
        ap.error("package directory not found: %s" % args.package_dir)

    skills_home = os.path.join(root, ".agents", "skills")
    skill_roots = []
    skill_entries = []
    if os.path.isdir(skills_home):
        for name in sorted(os.listdir(skills_home)):
            candidate = os.path.join(skills_home, name)
            if os.path.isdir(candidate) or os.path.islink(candidate):
                skill_entries.append(candidate)
            if os.path.isdir(candidate) and os.path.isfile(os.path.join(candidate, "SKILL.md")):
                skill_roots.append(candidate)

    # Keep checking after a layout failure so one run reports all useful findings.
    root_layout = args.layout == "root"
    skill_root = root if root_layout else (
        skill_roots[0] if len(skill_roots) == 1 else os.path.join(skills_home, "<skill-name>"))
    skill = os.path.join(skill_root, "SKILL.md")
    references = os.path.join(skill_root, "references")
    clusters_dir = os.path.join(references, "clusters")
    provenance = os.path.join(root, "transworld-identity", "provenance.md")
    episodic = os.path.join(root, "transworld-identity", "episodic.md")
    results = []

    if root_layout:
        aliases_ok = len(skill_entries) == len(skill_roots) <= 1 and all(
            Path(p).is_symlink() and Path(p).resolve() == Path(root).resolve()
            for p in skill_roots)
        layout_ok = os.path.isfile(skill) and aliases_ok
        layout_detail = ("canonical root SKILL.md; discovery alias optional in explicit root layout"
                         if layout_ok else
                         "root layout requires SKILL.md and at most one valid discovery alias to the same root; separate skill copies are not allowed")
    else:
        layout_ok = len(skill_roots) == 1
        if args.structure_revision == 2:
            layout_ok = layout_ok and Path(skill_root).is_symlink() and Path(skill_root).resolve() == Path(root).resolve()
        layout_detail = (
            "one discoverable skill exists under .agents/skills/"
            if layout_ok else
            "expected exactly one .agents/skills/<name>/SKILL.md; found %d" % len(skill_roots)
        )
    if args.structure_revision == 2:
        issues = structure_issues(root)
        results.append(check('S9', 'error', not issues, '; '.join(issues) or 'reconstruction scope and host boundaries present; editorial responsibilities require source review'))
    results.append(check("S1", "error", layout_ok, layout_detail))
    results.append(check("S2", "error", os.path.isfile(skill),
                         "SKILL.md exists at the selected runtime root"
                         if os.path.isfile(skill) else
                         ("missing root SKILL.md" if root_layout else "missing .agents/skills/<name>/SKILL.md")))
    core = read(skill) if os.path.isfile(skill) else ""
    fixed = args.require_fixed_labels or uses_fixed(core, skill_root, root)
    routes = dict(ROUTES) if fixed else {'voice': 'references/voice.md', 'frameworks': 'references/frameworks.md'}
    if args.routes:
        supplied_routes = json.loads(read(args.routes))
        if args.structure_revision == 2 and 'scope' in supplied_routes:
            results.append(check('S9', 'error', False, 'legacy runtime_routes.scope requires passage review and plan migration'))
        routes.update(supplied_routes)
    refs_ok = os.path.isdir(references) and all(
        isinstance(p, str) and not Path(p).is_absolute() and '..' not in Path(p).parts and os.path.isfile(os.path.join(skill_root, p))
        for p in routes.values())
    if fixed:
        refs_ok = refs_ok and routes == ROUTES and args.structure_revision == 2
        results.append(check("S3", "error", refs_ok,
                             "fixed indexes present" if refs_ok else "need both fixed indexes and revision 2 routes"))
    else:
        results.append(check("S3", "error", refs_ok,
                             "references/, voice.md, and frameworks.md present" if refs_ok else "need references/ with voice.md and frameworks.md"))
    prov_ok = os.path.isfile(provenance) and not os.path.islink(provenance)
    results.append(check("S4", "error", prov_ok, "transworld-identity/provenance.md present outside .agents/" if prov_ok else "missing project-level transworld-identity/provenance.md"))
    if not fixed:
        results.append(check("S4", "warn", os.path.isfile(episodic),
                             "transworld-identity/episodic.md present" if os.path.isfile(episodic) else "episodic.md absent (optional in legacy layouts)"))
    misplaced = []
    if os.path.isdir(references):
        misplaced.extend(rel(path, root) for path in Path(references).rglob("question-map.json"))
        for path in markdown_files(references):
            if os.path.basename(path) in ("provenance.md", "episodic.md", "recognition-profile.md", "validation.json", "evidence.json"):
                misplaced.append(rel(path, root))
    results.append(check("S5", "error", not misplaced,
                         "no ledger files under references/" if not misplaced else "ledger file(s) wrongly under references/: " + ", ".join(misplaced)))
    modules = list(markdown_files(clusters_dir)) if os.path.isdir(clusters_dir) else []
    results.append(check("S6", "warn", True,
                         "fixed framework and voice files" if fixed else
                         "cluster modules directory is references/clusters/" if os.path.isdir(clusters_dir) else "topic modules may use an equivalent existing layout"))

    fields = frontmatter(core) if core else None
    c1_ok = fields is not None and bool(fields.get("name")) and bool(fields.get("description"))
    results.append(check("C1", "error", c1_ok,
                         "frontmatter has name and description" if c1_ok else "frontmatter needs non-empty name and description"))
    path_name = os.path.basename(skill_root)
    declared_name = fields.get("name", "") if fields else ""
    if root_layout:
        alias_names = [os.path.basename(p) for p in skill_entries]
        safe_name = bool(declared_name) and declared_name not in {".", ".."} and not re.search(r"[/\\]", declared_name)
        name_ok = safe_name and (not alias_names or alias_names == [declared_name])
        name_detail = ("root skill name is declared; any discovery alias matches (repository name may differ)"
                       if name_ok else "root skill needs a valid declared name and any discovery alias must match it")
    else:
        name_ok = bool(declared_name) and declared_name == path_name
        name_detail = ("frontmatter name matches .agents/skills directory" if name_ok else
                       "frontmatter name '%s' must match skill directory '%s'" % (declared_name or "<missing>", path_name))
    results.append(check("C1b", "error", name_ok, name_detail))
    description = fields.get("description", "") if fields else ""
    found_audit = [word for word in AUDIT_WORDS if re.search(r"\b%s\b" % re.escape(word), description, re.I)]
    c2_ok = bool(description.strip()) and not found_audit
    results.append(check("C2", "error", c2_ok,
                         "description is non-empty and runtime-facing" if c2_ok else
                         "description empty or contains audit/meta vocabulary: " + ", ".join(found_audit)))
    if args.headings:
        try:
            anchors = [line.strip() for line in read(args.headings).splitlines() if line.strip() and not line.lstrip().startswith("#")]
        except OSError as exc:
            ap.error(str(exc))
        heading_text = "\n".join(re.findall(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", core, re.M))
        absent = [anchor for anchor in anchors if anchor.casefold() not in heading_text.casefold()]
        results.append(check("C3", "error", bool(anchors) and not absent,
                             "all configured heading anchors present" if anchors and not absent else
                             ("headings file contained no anchors" if not anchors else "missing heading anchors: " + ", ".join(absent))))
    else:
        results.append(check("C3", "warn", True,
                             "skipped: no --headings file supplied (subject-language cores need supplied anchors)"))
    found_bans = [value for value in BAN_STRINGS if value.casefold() in core.casefold()]
    results.append(check("C4", "error", not found_bans,
                         "no banned implementation strings in core" if not found_bans else "banned strings in core: " + ", ".join(found_bans)))
    on_disk = {rel(path, skill_root) for path in modules}
    # Parse targets from the text, independently of the files that happen to exist.
    runtime_files = ([skill] if core else []) + list(markdown_files(references))
    missing_links = []
    hidden_links = []
    for source in runtime_files:
        for target in sorted(local_targets(read(source))):
            dest = os.path.normpath(os.path.join(os.path.dirname(source), target))
            if not os.path.isfile(dest) and source == skill and "/" not in target:
                parent = references if target in {"voice.md", "frameworks.md", "scope.md"} else clusters_dir
                dest = os.path.join(parent, target)
            actual = Path(dest).resolve()
            safe_root = Path(skill_root).resolve()
            if (not actual.is_relative_to(safe_root) or 'transworld-identity' in actual.parts
                    or actual.name.casefold() in ('question-map.json', '.ds_store')):
                hidden_links.append(rel(source, skill_root) + ': ' + target)
            if not os.path.isfile(dest):
                missing_links.append(rel(source, skill_root) + ": " + target)
    for source in runtime_files:
        text = read(source)
        if re.search(r'transworld-identity/|fidelity-ledger/|\bquestion-map\.json\b', text, re.I):
            hidden_links.append(rel(source, skill_root) + ': assessment route in runtime')
        if Path(source).resolve().is_relative_to(Path(root, 'transworld-identity').resolve()):
            hidden_links.append(rel(source, skill_root) + ': symlink exposes assessment')
    results.append(check('S7', 'error', not hidden_links, 'runtime/evaluation separation' if not hidden_links else '; '.join(hidden_links)))
    local_paths, raw_sources = [], []
    for path in markdown_files(root):
        if any('transworld-identity/' + tree + '/' in rel(path, root) for tree in ('runs', 'history', 'migrations', 'archive', 'archives', 'snapshots')):
            continue
        if re.search(r'(?:/Users/|/home/|/private/tmp/|[A-Z]:\\Users\\)', read(path)):
            local_paths.append(rel(path, root))
    for path in Path(root).rglob('*'):
        if path.is_file() and '.git' not in path.parts and path.suffix.lower() in ('.pdf', '.epub', '.docx'):
            raw_sources.append(path.relative_to(root).as_posix())
    results.append(check('S8', 'error', not local_paths and not raw_sources,
                         'no detected raw books or local paths' if not local_paths and not raw_sources else ', '.join(local_paths + raw_sources)))
    referenced = set()
    for target in local_targets(core):
        if target in {"voice.md", "frameworks.md", "scope.md", "SKILL.md"}:
            continue
        candidate = target if "/" in target else "references/clusters/" + target
        if candidate.startswith("references/clusters/"):
            referenced.add(candidate)
    # Compact code-form names in the core are relative to its cluster load list.
    missing = sorted(referenced - on_disk)
    unreferenced = sorted(on_disk - referenced)
    details = []
    if missing or missing_links:
        details.append("referenced but missing: " + ", ".join(missing + missing_links))
    if unreferenced:
        details.append("on disk but not in core: " + ", ".join(unreferenced))
    results.append(check("C5", "error", not details, "runtime links and disk agree" if not details else "; ".join(details)))
    # In fixed profiles a literal code such as C12 may be a source locator.
    # Link integrity is checked by path and by the work map for that profile.
    if not fixed:
        known_ids = resolve_module_ids(modules)
        cited = set()
        for path in runtime_files:
            cited.update(token.lower() for token in CITATION_RE.findall(read(path)))
        unresolved = sorted(cited - known_ids)
        results.append(check("C6", "error", not unresolved,
                             "all cNN citations resolve to a module" if not unresolved else "unresolved cluster citations: " + ", ".join(unresolved)))

    standing = [Path(skill)]
    if refs_ok or fixed:
        standing.extend(Path(skill_root, (ROUTES if fixed else routes)[role]) for role in ('voice', 'frameworks'))
    # Include equivalent paths kept by a migration, even when a module is
    # missing from the router. Only the standing files are exempt.
    questions = [Path(path) for path in markdown_files(references) if Path(path) not in standing]
    coverage = None
    try:
        if fixed:
            coverage = inspect_fixed(skill_root, root)
        else:
            coverage = inspect_questions(Path(root), Path(skill_root), 'transworld-identity',
                                         questions, standing, required=args.require_question_map)
        results.append(check("Q1", "error", True, format_counts(coverage)))
    except (ValueError, OSError) as exc:
        results.append(check("Q1", "error", False, f"question-map: {exc}"))

    estimates = None
    if fixed and coverage:
        costs = {rel(p, skill_root): estimate_tokens(p)['tokens_est'] for p in standing + questions}
        estimates = {'standing_tokens_est': round(sum(costs[n] for n in ('SKILL.md', *INDEXES)), 2)}
    if args.plan:
        try:
            if not estimates:
                raise ValueError('--plan requires a valid fixed profile')
            cases = check_plan(json.loads(read(args.plan)), costs)
            estimates['case_tokens_est'] = {
                c['id']: round(costs['SKILL.md'] + sum(costs[n] for n in set(c['references'])), 2)
                for c in cases}
            results.append(check("Q2", "error", True, "explicit indexes and depth coverage"))
        except (ValueError, OSError, KeyError, TypeError) as exc:
            results.append(check("Q2", "error", False, f"case selection: {exc}"))

    if prov_ok:
        bad_lines = []
        for number, line in enumerate(read(provenance).splitlines(), 1):
            stripped = line.strip()
            first = re.match(r"^([A-Za-z]+)\b", stripped)
            imperative = first and first.group(1).lower() in IMPERATIVES
            second_person = bool(re.search(r"\byou\b", line, re.I) or "你" in line)
            if imperative or second_person:
                bad_lines.append(str(number))
        results.append(check("L1", "warn", not bad_lines,
                             "no second-person or bare-English-imperative lines found" if not bad_lines else
                             "possible second-person/imperative line(s): " + ", ".join(bad_lines)))
        results.append(check("L2", "error", bool(read(provenance).strip()),
                             "provenance records the build contract and source/editorial lineage; content requires source review"))
    else:
        results.append(check("L1", "warn", True, "skipped: provenance.md is missing (reported by S3)"))
        results.append(check("L2", "error", False, "cannot check first provenance heading because provenance.md is missing"))
    if os.path.isfile(episodic) and not fixed:
        content = read(episodic)
        meaningful = len(re.sub(r"\s+", "", content)) > EPISODIC_FLOOR
        explains = bool(re.search(r"^\s{0,3}#{1,6}\s+.*(?:why|为什么)", content, re.I | re.M))
        results.append(check("L3", "error", meaningful or explains,
                             "episodic.md exceeds near-empty floor" if meaningful else
                             ("episodic.md explains its small size" if explains else "episodic.md is near-empty without a why/为什么 section")))
    else:
        results.append(check("L3", "error", True, "optional episode material uses the active source record"))
    score_files = []
    if os.path.isdir(references):
        for path in markdown_files(references):
            if SCORE_PATTERN.search(read(path)):
                score_files.append(rel(path, root))
    results.append(check("X1", "error", not score_files,
                         "references contain no numeric composite/probe score pattern" if not score_files else
                         "numeric score pattern under references/: " + ", ".join(score_files)))

    if args.print_hash:
        try:
            print(runtime_hash(skill_root))
            return 0
        except (OSError, ValueError) as exc:
            ap.error(str(exc))
    if args.release:
        results.extend(release_checks(skill_root, args.fidelity or os.path.join(root, "transworld-identity", "fidelity.json")))

    effective = [{**item, "effective_level": "error" if args.strict and item["level"] == "warn" else item["level"]}
                 for item in results]
    failed = [item for item in effective if not item["ok"] and item["effective_level"] == "error"]
    artifact = {"structure_revision": args.structure_revision, "layout": args.layout, "package": root, "skill_root": skill_root, "strict": args.strict, "checks": effective,
                "question_map": coverage, "size_counter": "token_count.py heuristic, defaults, whole files",
                "size_advisories": size_advisories(skill_root, standing, questions),
                "errors": len(failed), "warnings": sum(not x["ok"] and x["level"] == "warn" for x in effective),
                "verdict": "FAIL" if failed else "PASS"}
    if estimates:
        artifact['load_estimates'] = estimates
        print(f"Standing load ~{estimates['standing_tokens_est']:,.0f} tokens (heuristic, advisory only)")
        for case, amount in estimates.get('case_tokens_est', {}).items():
            print(f'  {case} ~{amount:,.0f} tokens')
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(artifact, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        print("wrote %s" % args.json)
    print("\n=== package validation ===")
    print("check  level  result  detail")
    for item in effective:
        outcome = "OK" if item["ok"] else "FAIL"
        level = item["effective_level"]
        print("%-5s %-6s %-6s %s" % (item["check"], level, outcome, item["detail"]))
    if artifact["size_advisories"]:
        print(f"\nSize advisories only ({artifact['size_counter']}). Check routing and preserve necessary arguments.")
        for row in artifact["size_advisories"]:
            print(f"  {row['file']} ~{row['tokens_est']:,.0f} tokens, review point {row['review_point']:,}")
    print("\n%s — %d error(s), %d warning(s)%s" % (
        artifact["verdict"], artifact["errors"], artifact["warnings"], " (warnings promoted by --strict)" if args.strict else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
