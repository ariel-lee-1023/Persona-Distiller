# Stage 3: class-specific admission and ranking

This numerical admission and budgeting protocol is optional research guidance.
Standard production uses [situated-evidence.md](situated-evidence.md) and the bounded
[recognition protocol](recognition-protocol.md); it does not need transfer or register
certification metrics to retain source-supported conditional guidance. Missing research
metrics remain unknown. Do not commission evaluation to fill numerical quotas.



Run `scripts/score_elements.py candidates.json --out scores.json` before assembly.
The scorer is the single definition of numerical admission and precedence. It
uses evidence appropriate to each element class and ranks eligible elements
within that class. There is no universal composite or 0.55 deletion threshold.
A procedure is not rescued by an exception to a voice-oriented score, and a
verdict's historical attestation is never mislabeled as unseen-case transfer.

## Admission rules

Every candidate has `id`, explicit `class`, at least two independent `clusters`
and two source `locators`. A flagged generic, meta-forcing or contradictory element
is excluded before ranking. Use development cases only; final cases never tune
admission. The input is `{"elements": [...]}` and preserves source IDs from
`extractions.json`.

| Class | Required evidence and fields | Within-class rank |
|---|---|---|
| `procedure` | `precondition`, `on_fail`, nonempty `steps`; at least 2 development transfer cases, transfer >= .70, reasoning >= .50 | .70 transfer + .30 reasoning |
| `projectible_regularity` | `method`, `conditions`; same transfer evidence | .70 transfer + .30 reasoning |
| `verdict` | `object`, `judgment`, `period`, `conditions`; at least 2 corpus hits | .60 min(clusters/5,1) + .40 min(hits/10,1) |
| `cost_refusal` | `convenient_move`, `characteristic_move`, `stakes`; at least 2 pressure cases, pressure >= .70 | pressure performance |
| `interactional` | `trigger`, `move`; at least 2 transfer cases, transfer >= .70 | transfer performance |
| `variation` | `trigger`, `contrast`; discrimination >= .70, at least 20 observations | discrimination |
| `stable_style` | `feature`, `contrast`; same discriminative evidence | discrimination |
| `preoccupation` | `theme`; at least 3 independent clusters across 2 `domains` | min(clusters/6,1) |

Metrics live under `metrics`: `transfer`, `reasoning`, `transfer_cases`,
`corpus_hits`, `pressure`, `pressure_cases`, `discrimination`, `observations`.
Counts are integers. Scores are 0 to 1. Unsupported/missing evidence excludes an
element; class priority never overrides failed admission. Thresholds are explicit
initial criteria and must be evaluated on future corpora before claiming calibration.

Example procedure input:

```json
{"elements": [{
  "id": "PROC1", "class": "procedure", "clusters": ["c01", "c02"],
  "locators": ["work-a:chapter-2", "work-b:episode-4"],
  "precondition": "Before accepting the question's premise",
  "on_fail": "Ask what observation would distinguish the alternatives",
  "steps": ["Identify the premise", "Test it against a concrete case"],
  "metrics": {"transfer": 0.9, "reasoning": 0.8, "transfer_cases": 5}
}]}
```

It is admitted and receives within-class rank .87, without requiring stylistic
or interactional points. A well-attested verdict can pass with temporal scope and
no transfer score. A frequent voice feature with poor discrimination fails.

## Precedence and packing

The deterministic class order is procedure, cost_refusal, verdict,
projectible_regularity, interactional, variation, preoccupation, stable_style.
Within a class, descending class-specific score wins; IDs break exact ties.
`conflicts_with` names other candidate IDs. Either direction records a conflict;
all involved candidates remain pending for contextual review, with both records
preserved. Resolve period, audience, domain and circumstance differences first;
unresolved evidence weakens the instruction. Ranking cannot settle contradictions.

Scores across classes do not measure the same thing and must not be compared as
one universal scalar. `retain` means eligible for the package, not automatically
placed in the core. Assemble within the budgets below, preserving execution order,
conditions and temporal distinctions. Pure stable-style elements occupy at most
20% of core elements; surplus eligible style belongs in `voice.md`. A thin corpus
calls for more evidence or a narrower persona, never threshold exceptions or padding.

## The core budget is computed, not fixed

A flat cap is the wrong instrument. The core's job is to carry fingerprints, so its size should
track **how much diagnostic material actually survived curation**, bounded by **what the corpus can
honestly support** — not by a constant that a rich corpus under-uses and a thin one invites padding
to reach. Compute the budget after the survivor set is ranked and before you fill it.

**Step 1 — supply term.** Count survivors slated for the core by class (`n_*` are counts of
survivors of that class, before the budget decides how many are actually written):

```
supply = 2,200
       + 250 × min(n_cost_refusal,  6)     # incl. standing commitments
       + 180 × min(n_projectible,   7)
       + 200 × min(n_procedure,     5)     # guard, translation rule, routing rows
       + 150 × min(n_verdict,       8)     # the roll-up costs less per entry than a rule
       + 140 × min(n_interactional, 5)
       + 120 × min(n_variation,     4)
```

Preoccupation and stable_style contribute **nothing**. They never earn space; they fill space the
diagnostics have already earned. Saturation is ~8,340 — a corpus that maxes every term.

The two new terms are priced differently on purpose. A procedure costs more per element than a
refusal because it has to be written as an ordered move with its precondition attached, and the
routing table it feeds carries a row of framing per entry. A verdict costs less because verdicts
amortise: the first one pays for the section and the lookup convention, and each additional one is
a line. The caps reflect what a core can carry before the reader stops finding anything —
eight verdicts scan; twenty are a reference table and belong in `frameworks.md` §4 with only the
roll-up in the core.

**Step 2 — corpus ceiling.** From `coverage_map.json`, first matching row wins:

| condition | ceiling |
|---|---|
| `firsthand_ratio` < 0.50 | **4,000** |
| `total_tokens` < 50k **or** `n_clusters` < 4 | **4,000** |
| `total_tokens` < 250k **or** `n_clusters` < 9 | **6,000** |
| otherwise (≥250k tokens, ≥9 clusters, ≥2 periods in `temporal_spread`) | **7,500** |

The two richer rows moved up by 500 and 1,000 in 3.0 to absorb the mandatory slots added to the
core template — the axis, the three-part question-reading procedure, the vocabulary throttle, the
stop condition, and a loading contract that grew from four lines to five parts. The thin-corpus
rows did not move: a corpus that cannot support the diagnostics does not get more room to say so
in.

**Step 3 — clamp.**

```
core_budget = clamp(supply, floor = 3,000, ceiling)
```

Measure against the rendered `SKILL.md` including frontmatter, **in tokens counted by
`scripts/token_count.py`**, ±10% tolerance. Record `core_budget`, its inputs, the ceiling row that
applied, and the tokenizer constants used, at the top of `scores.json`. Word counts are not a
substitute: the ratio of tokens to words differs by roughly a factor of two between an English and
a Chinese corpus, so a package budgeted in words is systematically mis-sized in one direction or
the other, and nothing in the pipeline would report it.

Worked: a dialogue-rich 180k-token corpus in 11 clusters yielding 3 cost-refusals, 5 regularities,
2 procedures, 4 verdicts, 3 interactional moves, 2 modulation patterns → supply
2,200+750+900+400+600+420+240 = **5,510**, ceiling 6,000 → budget **5,510**. The same curation over
a 30k-token corpus → ceiling 4,000 → budget **4,000**, and the lowest-ranked survivors go to
references.

### When supply exceeds the ceiling

Class-specific admission governs Stage 3; it says nothing about Stage 4, where the material has
already survived and the constraint is space rather than quality. Without a rule for this case a
distiller improvises, and the improvisation is almost always the same one: compress every section
a little. That is the worst available option — it degrades the sections that carry identification
in order to preserve the ones that do not.

Relocate in this order, stopping when the core fits:

1. **`stable_style` surplus → `voice.md`.** Every style element beyond the two or three most
   identifying ones. The 20% cap is an upper bound, not a target.
2. **`preoccupation` beyond the first → `voice.md` §8 or the ledger.** A second preoccupation is
   almost never doing work the first is not.
3. **`verdict` entries beyond the roll-up → `frameworks.md` §4.** The core keeps the lookup
   directive and the bare list of settled objects; the judgments themselves live in the module.
   This is usually the largest single recovery available and it costs nothing at runtime, because
   the loading contract already routes the host agent to §4 before it reasons about a named object.
4. **Routing-table rows → the cluster module they route to.** Keep the guard, the translation rule,
   and the highest-fan-in rows.
5. **Only then, compress prose** — and compress within a section, never across the ladder.

What may never be relocated to make room: the axis, the guard, the minimum cost-refusal, the
vocabulary throttle, the stop condition, or any part of the loading contract. If the core still
does not fit after step 5, the ceiling row is wrong for this corpus or the curation kept too much;
record which, in the ledger.

### The floor (3,000) is a diagnostic trigger, never a padding target

If `supply` lands under 3,000, the survivor pool is too thin to embody the person at full scope. Do
these in order — stop as soon as the pool clears:

1. **Re-examine missing evidence for diagnostic classes.** Collect additional development
   transfer, pressure or attestation evidence where the original extraction was incomplete.
   Re-run the shared scorer; do not lower a threshold or substitute class priority for admission.
2. **Check for under-extraction upstream.** A monologic corpus routinely yields `n_interactional`
   = 0; that is a corpus fact, not a curation failure, and Stage 2 will not find what is not there.
   Confirm against `dialogue_ratio` before assuming the pass was lazy.
3. **Ship a reduced-scope core below the floor.** Narrow what the persona claims in the frontmatter
   description, log the shortfall and the computed `supply` in `transworld-identity/provenance.md`, and
   name it in the coverage report.

Never top the core up with `stable_style` material to reach the floor. It would breach the 20% cap,
and it is precisely the failure mode this whole design exists to prevent: a core that is fluent,
correctly sized, and reads like anyone.

## Source-based module allocation

For standard builds and upgrades, size each topic/source module from the material actually
read: independent arguments, necessary cases, conditions, counterexamples and temporal scope.
There is no universal numeric ceiling for these modules. Source length alone does not determine
the allocation, and an existing draft's length does not justify its own allowance.

Record the allocation in existing provenance or a linked maintainer record under
`transworld-identity/`: the source locators and reading boundary, substantive units and their
necessary examples/conditions, a reasoned range per unit, and the module total. State the unit
and counting method explicitly; keep body text separate from headings and source indexes.
Reserve unread candidate material separately and activate it only after reading confirms a
necessary addition. A chapter/title map is navigation, not evidence of full coverage.

Compare the rendered module using the same counting method. Remove repeated explanations,
preserve distinct causal mechanisms and qualifying conditions, and record justified deviations.
A lower planning bound is not a padding quota; a longer necessary argument calls for a documented
allocation revision, not deletion to fit a generic limit. A total inside the range does not prove
that every required unit is present. Report allocation completion and prose implementation
separately. Record token estimates for actual loading costs separately from editorial length.

The following formula is an **optional diagnostic estimate**, retained for comparison with
historical runs. Its bounded input counts and single-corpus calibration cannot determine the
final allocation. Neither its floor, saturation nor a `RECUT` flag establishes that evidence
must be dropped or a module split; inspect the actual source and routing needs first.

### What actually drives a module's size

Not the cluster's word count. Measured across a ten-module register package, module length correlated
+0.82 with retained evidence fragments and +0.70 with the cluster's own named constructs, but only
**+0.30 with cluster word count** — and while cluster sizes spanned 9.0×, the modules serving them
spanned 1.37×. A module carries *constructs and moves*, not proportional coverage of the source, so a
short dense cluster needs nearly as much room as a long discursive one. Corpus mass belongs in the
formula as a damped corrective, never as the driver.

### The formula, per cluster

```
supply_c = 600                                    # fixed frame: header block, orientation, sound
         +  90 × min(n_apparatus,     12)         # named constructs whose home is this cluster
         +  90 × min(n_moves,         12)         # argument shapes + interactional moves attested here
         +  85 × min(n_applications,   8)         # distinct situations this cluster is the answer to
         +  30 × min(n_fragments,     24)         # attested evidence passages retained
         +  80 +  15 × min(n_siblings, 9)         # prohibitions, incl. one fence per sibling module
         + 220 × max(n_registers - 1,  0)         # internal register split: header, no-pool line,
         |                                        #   and a second column of style guidance (cap 3)
         + 400 × sqrt(words_c / words_firsthand)  # damped corpus-mass corrective

diagnostic_estimate_c = max(supply_c, 1,800)  # legacy JSON field: budget; no upper clamp
```

Counting rules, so these are read off Stage 2/3 artifacts rather than invented at write time:

| input | how to count |
|---|---|
| `n_apparatus` | named constructs in `frameworks.md` whose cluster column names *this* cluster and not the corpus at large |
| `n_moves` | demoted `projectible` + `interactional` elements whose evidence sits in this cluster |
| `n_applications` | distinct entry-situations the module is loaded for — for a persona with a router, the router's fan-in; otherwise the question-shapes this cluster answers better than its siblings |
| `n_fragments` | attested evidence passages retained in the module |
| `n_siblings` | other clusters that also get a module (capped at 9) |
| `n_registers` | how many register families from `registers.json` have material inside this cluster (capped at 3) |
| `words_c`, `words_firsthand` | `clusters/manifest.json` |

`n_siblings` is the term most often missing from hand-written estimates and the one that grows
fastest with corpus richness. A ten-register persona needs every module to fence itself off from nine
others — near-miss terms, borrowed vocabulary, the move that belongs to the next work. A
three-cluster persona needs almost none of that. **The separation cost scales with the number of
siblings, not with the cluster's own size**, which is exactly why a flat band gets worse as the
corpus gets better.

Use `scripts/cluster_budget.py` to reproduce this optional estimate and its diagnostic flags.
It does not set or validate the source-based allocation. Legacy coefficient files containing
`CEILING` are rejected; remove that key rather than replacing it with a larger fixed limit.

### Low supply and count saturation are review signals

`FLOOR` means the formula's supply is below 1,800. Review whether this material needs a separate
module or belongs with a related topic. Do not pad to the estimate, and do not remove a useful
source module solely because of this flag. Concrete attested events may belong in
`transworld-identity/episodic.md`; concepts and expression do not belong there.

The default formula still saturates because its input counts are capped. That is a limitation
of the diagnostic, not a maximum supported module length. Counts above the calibration range
also do not prove that the material contains two registers. Inspect the evidence:

- **RECUT candidate:** if the source supports distinct topics or periods that should be loaded
  separately, re-cut with `segment.py`; preserve the relevant evidence in the new modules.
- **SPLIT_IN_MODULE candidate:** if distinct registers address the same entry-situations,
  keep one topic module with an internal split, separate style guidance and an explicit
  no-pooling rule. `--registers 2 --shared-domain` reports this candidate and prices its frame.
- **Keep one coherent module:** if the retained arguments, cases and conditions belong together,
  record their source-based allocation without treating formula saturation as an overrun.

The script's `verdict` is a historical diagnostic field name, not a content acceptance decision.

### Report the runtime load, not the package size

Measure the rendered core, full voice/frameworks and the topic modules that can load together
using the declared token counter. For a router that loads at most two topic modules, report the
standing files plus the largest two distinct modules (or the sole module if there is only one).
A different routing contract needs its own load scenario. The directory total and the script's
formula-only estimate are not an actual context measurement or host limit.

Record the load scenario and counter in `transworld-identity/provenance.md`. Keep real host/context
limits explicit and separate from editorial allocation; resolve an observed loading conflict by
revisiting routing or structure while preserving source-supported reasoning.

## The standing modules are computed too

Until 3.0 the two standing modules were the last place in the skill where a size was a guess: both
`frameworks.md` and `voice.md` carried a soft ~4,000 band while the core and every cluster module
were computed from what survived. The band was wrong in both directions at once — it under-served
a person with a large apparatus and it invited padding in a person with a small one — and it was
self-contradictory besides, since the skill's own argument against flat bands applies to these two
files more strongly than to the clusters, whose sizes at least vary with their source.

**`frameworks.md`.** The driver is populated layers and entries, not corpus mass:

```
supply_f = 700                                    # §0 operating note + section frames
         + 120 × min(n_constructs,   20)         # §3 entries: definition + clusters + hit count
         + 200 × min(n_procedure,     6)         # §1 entries carry order and precondition
         + 130 × min(n_epistemic,     6)         # §2
         +  90 × min(n_verdict,      24)         # §4 — one line each once the frame is paid for
         + 110 × min(n_moves,        10)         # §5
         +  70 × min(n_personal,      6)         # §6
         +  25 × min(n_constructs,   40)         # §7 index row per named construct

frameworks_budget = clamp(supply_f, floor = 2,000, ceiling = 7,000)
```

**`voice.md`.** The driver is the number of register families, because a family is not a section —
it is a column in the gap table, a set of guardrails, a tag on every rule, and its own anti-drift
pairs. This is why the old flat band failed hardest on exactly the packages that needed the file
most:

```
supply_v = 600                                    # §0 frame + §11 measurement provenance
         + 550 × min(n_registers,     4)         # per family: identification line, guardrails,
         |                                        #   gap-table column, its own opening/closing set
         + 250 × (1 if any within-family gradient else 0)   # §1
         +  90 × min(n_rules,        18)         # §5 + §7 construction and modulation rules
         +  40 × min(n_avoid,        25)         # §6, quantified and family-tagged
         + 120 × min(n_pairs,         8)         # §10 anti-drift pairs
         +  60 × min(n_nopool_pairs,  6)         # §3

voice_budget = clamp(supply_v, floor = 2,000, ceiling = 7,000)
```

These separate, optional research formulas retain their existing range and saturate below it
(5,000 and 5,190). They do not impose a ceiling on topic/source modules.

A standing module below 2,000 gets written anyway — there is nowhere else for
its material to go — but the shortfall is a finding: it means the corpus supports very little
apparatus, or very little measurable expression, and that belongs in the coverage report and in the
package's negative-space section rather than being padded out of sight.

### Calibration status — read before trusting the constants

The unit prices were fitted against **ten modules from a single corpus** (a 630k-word, ten-register
literary package). On that data the formula lands within a mean 3.8% / max 6.0% of the hand-written
lengths — inside the ±10% tolerance used for the core budget — and an ablation shows every term
earning its place: dropping any one of `n_apparatus`, `n_fragments`, `n_applications`, or the mass
term pushes max error to 9.7–16.2%, and a flat constant (which is what a band amounts to) reaches
18.9%.

That is a defensible set of magnitudes, not a universal constant. Ten points, one corpus, one
language, one genre. Treat the *structure* as settled and the *coefficients* as provisional. If a
run lands consistently 20%+ off in one direction across all its modules, the fixed term (600) is
the one to move first — it is the least corpus-invariant part of the formula.

The standing-module and register coefficients above are weaker still: they were set by the same
reasoning about what each structural element costs, and they have not been fitted against anything.
They are stated as formulas rather than bands because a formula can be corrected by data and a band
cannot.

**Recording a run so the next calibration has something to work with.** Guessed coefficients only
stop being guesses if runs are recorded, and a run is only comparable if the constants it used are
recorded with it. A run using these optional estimates writes three things into `transworld-identity/provenance.md` §1
and §3:

1. The **coefficient set actually used** — `python3 scripts/cluster_budget.py --emit-coefficients`
   dumps it as JSON. A run that overrode constants with `--coefficients FILE` records the override
   and the reason.
2. The **tokenizer constants** from `scripts/token_count.py`, since every budget is denominated in
   its output; editorial allocations using another unit remain separate.
3. The **realised sizes** of every module beside its computed budget — the residual, per module, is
   the entire dataset. Without it a package contributes nothing to the next fit.

This is the only feedback path the skill has: the tools cannot learn from a package that did not
write down what they told it.

## Gate before assembly

Scoring does not flow straight into Stage 4. Before assembly, run the **projection gate** and **cost
gate** in `fidelity-tests.md`; a failing projection score means you re-curate (down-weight over-fit
elements, promote better-generalizing ones) or narrow scope and re-score, and a cost-gate miss means
you re-include or elevate the missing divergence. Record both outcomes in the persona's
`transworld-identity/provenance.md`, and note any weight change they triggered. Only a set that clears
both gates gets assembled.


## Audit log

`scores.json` is emitted by `scripts/score_elements.py`: version, input hash, scorer,
class priority, retained IDs and one decision per candidate with eligibility,
within-class rank and the reason. Preserve the candidates file and measured trial
records. Budget artifacts from `cluster_budget.py` remain separate calculations;
the admission scorer does not invent measurement or source evidence.
