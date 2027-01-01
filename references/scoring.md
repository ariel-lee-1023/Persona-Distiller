# Stage 3: class-specific admission and ranking

The numerical admission rules and formula diagnostics here are optional research guidance.
Source-based allocation applies to all builds; it does not require these diagnostics.
Standard production uses [situated evidence](situated-evidence.md) and the
[source allocation](#source-based-module-allocation) below. Skip all performance
metrics, scoring and recognition during ordinary distillation.



For commissioned numerical research, run `scripts/score_elements.py candidates.json --out scores.json` before assembly.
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
placed in the core. Assemble according to the source-based allocations below, preserving
execution order, conditions and temporal distinctions. Keep the core's sound orientation concise.
Place conditional expression guidance in the voice index and evidence-supported detail
under the appropriate voice headings.
A thin corpus calls for a scope review within the authorized reading boundary, never threshold
exceptions, automatic research expansion or padding.

## Core and standing-file responsibilities

Apply [source-based allocation](#source-based-module-allocation) to the three
standing files and each populated [fixed-label](fixed-labels.md) depth file.
None has a fixed or corpus-tier numeric ceiling.

| file | material that earns space |
| --- | --- |
| `SKILL.md` | activation/loading and language rules, question-reading procedures, characteristic priorities and costly commitments, necessary conditions, and routing that keeps these usable |
| `references/framework/index.md` | concise synthesis of the distinctions, explanations, ways of testing claims and conditional judgments needed across situations |
| `references/voice/index.md` | concise synthesis of expressive choices, interaction and changes with audience, register and stakes |

Read all three in full. Keep each index useful on its own and link to the
populated depth files in its folder. Give each substantial treatment one home
under the relevant heading. Keep complete reasoning, counterexamples, changes
over time and limits together. Leave unsupported depth files absent.

### Optional core diagnostic

For comparison with historical research records, the old count formula may still be recorded:

```
supply = 2,200
       + 250 × min(n_cost_refusal,  6)
       + 180 × min(n_projectible,   7)
       + 200 × min(n_procedure,     5)
       + 150 × min(n_verdict,       8)
       + 140 × min(n_interactional, 5)
       + 120 × min(n_variation,     4)

diagnostic_estimate = max(supply, 3,000)  # legacy field: core_budget.budget
```

There is no upper clamp. Count saturation and the conventional floor limit the usefulness of the
estimate; they neither reject a short core nor require padding, deletion or a scope reduction.
Review source support directly. Firsthand ratio, source mass and cluster count describe evidence
and coverage, not a length ceiling. Counted survivors are not a substitute for the actual allocation.

Record the estimate's inputs and token counter only when using it. Compare prose against the
source-based allocation in its declared unit, and measure the complete loaded file separately for
context planning. There is no universal ±10% acceptance band. Historical `ceiling`, `ceiling_rule`
and `over_ceiling*` fields may remain in old records; do not write them as current restrictions.

## Source-based module allocation

For standard builds, research builds and upgrades, size the core, both standing indexes and
each applicable depth file from the material actually read. Allow for arguments, procedures,
cases, conditions, counterexamples and changes over time. Give a revealing preference,
misstep, turn of phrase or digression room even when it adds no new inference. Cut generic
advice and repeated explanation before cutting the detail that gives a judgment its force.
There is no universal numeric ceiling for these runtime files. Source length alone does not determine
the allocation, and an existing draft's length does not justify its own allowance.

For [biographical sources](biographical-arguments.md), allocate space by distinct
questions, explanations, comparisons and supported methods. A life can sustain
several of these. A single explanation can run through many lives. Preserve the
argument even if the named verdict is already on file or the example appears once.

Record the allocation in existing provenance or a linked maintainer record under
`transworld-identity/`: the source locators and reading boundary, substantive units and their
necessary examples/conditions, a reasoned range per unit, and the file total. State the unit
and counting method explicitly; keep body text separate from headings and source indexes.
Reserve unread candidate material separately and activate it only after reading confirms a
necessary addition. A chapter/title map is navigation, not evidence of full coverage.

Build the range from the material before revising the file. Use existing passages
as a guide. Count what takes space, such as a rival explanation or a change from
an individual choice to an institutional outcome. No separate sample writing.

Give each argument one main passage. Budget later appearances for what they
add, such as a qualification, competing voice, changed judgment or necessary
contrast. A second case may need only a locator, or both cases may need to be
reconstructed for the contrast to work. Sum the main passages and additions
once. Account for navigation and any repetition needed for independent use
separately. On an upgrade, reopen the affected units even when the new source
fits an existing heading.

In the same record, map each retained unit to a heading or paragraph and
identify what survived a merger. Check that the intended question reaches the
passage with its reasoning intact. Record a reason for exclusions. A missing
argument takes priority over excess detail elsewhere, even in an oversized file.

Compare each rendered file using the same counting method. Remove repeated explanations,
preserve distinct causal mechanisms and qualifying conditions, and record justified deviations.
A lower planning bound is not a padding quota; a longer necessary argument calls for a documented
allocation revision, not deletion to fit a generic limit. A total inside the range does not prove
that every required unit is present. Report allocation completion and prose implementation
separately. Record token estimates for actual loading costs separately from editorial length.

### Review points for rendered files

`validate_package.py` uses the default `token_count.py` heuristic on each whole
file. Review the core above 5,000 estimated tokens and each standing index
above 6,000. Ordinary depth files use 5,000. Where the
inference warrants it, put `<!-- review: complex -->` (8,000) or
`<!-- review: long -->` (10,000) on its own line in the depth file.
Review headings and routes within the fixed set of files. Preserve
indispensable contrasts, reasoning and exceptions. These notices affect
neither warnings nor acceptance, including under `--strict`. No minimum
length applies. Record the reason for a longer treatment in provenance.

### Historical input-cluster diagnostics

The following formula and the RECUT and SPLIT_IN_MODULE examples describe
earlier cluster-based packages. They remain optional research comparisons.
Input clusters track evidence. These estimates never create runtime files,
determine label assignments or measure the cost of a fixed-label route.

#### Historical calibration sample

Measured across a ten-module register package, module length correlated
+0.82 with retained evidence fragments and +0.70 with the cluster's own named constructs, but only
**+0.30 with cluster word count** — and while cluster sizes spanned 9.0×, the modules serving them
spanned 1.37×. A module carries *constructs and moves*, not proportional coverage of the source, so a
short dense cluster needs nearly as much room as a long discursive one. Corpus mass belongs in the
formula as a damped corrective, never as the driver.

#### The formula, per cluster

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

#### Low supply and count saturation in historical runs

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

Use one declared counter for the rendered core, both complete standing indexes
and the populated depth files actually consulted together. Report the standing
cost separately from routes that add depth. Use actual file routes for cost estimates.
Do not stage requests or write samples. For a legacy or version 1 package measure its own
loading contract. Keep directory totals and cluster diagnostics separate.

Count each file once per route, including navigation and required supporting material. When the
host actually reads selected spans, identify those spans and compare their
combined cost with the whole-file scenario. A heading link alone gives no
savings. Label modeled loads as estimates. Recount with one counter and settings
before comparing builds or tools, especially for Chinese text.

Record the load scenario and counter in `transworld-identity/provenance.md`. Keep real host/context
limits explicit and separate from editorial allocation; resolve an observed loading conflict by
revisiting routing or structure while preserving source-supported reasoning.

## Optional historical standing-file diagnostics

These formulas describe the former single-file layout. Keep their historical
filenames and measurements in old records. Never apply their counts to the
two standing indexes or treat them as acceptance tests.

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

frameworks_diagnostic = max(supply_f, 2,000)  # legacy field: standing_budgets.frameworks.budget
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

voice_diagnostic = max(supply_v, 2,000)  # legacy field: standing_budgets.voice.budget
```

Neither diagnostic has an upper clamp. Their bounded counts and conventional floor are
calibration choices, not constraints on supported prose. A value below the floor is a reason to
inspect what the source supports, not to pad, omit a required file or infer insufficient coverage
from length alone. Report the actual source limits and avoid formula-driven expansion of reading.

### Calibration status — read before trusting the constants

The unit prices were fitted against **ten modules from a single corpus** (a 630k-word, ten-register
literary package). On that data the formula lands within a mean 3.8% / max 6.0% of the hand-written
lengths in that historical calibration; an ablation found every term
earning its place: dropping any one of `n_apparatus`, `n_fragments`, `n_applications`, or the mass
term pushes max error to 9.7–16.2%, and a flat constant (which is what a band amounts to) reaches
18.9%.

That is a historical calibration, not a universal sizing rule: ten points, one corpus, one
language, one genre. Both the structure and coefficients remain provisional. If a
run lands consistently 20%+ off in one direction across all its modules, the fixed term (600) is
the one to move first — it is the least corpus-invariant part of the formula.

The standing-module and register coefficients above are weaker still: they were set by the same
reasoning about what each structural element costs, and they have not been fitted against anything.
Their formulas remain optional diagnostics; they do not determine the source-based allocation.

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

## Commissioned research only

Scoring does not flow straight into Stage 4. Before assembly, run the **projection gate** and **cost
gate** in `fidelity-tests.md`; a failing projection score means you re-curate (down-weight over-fit
elements, promote better-generalizing ones) or narrow scope and re-score, and a cost-gate miss means
you re-include or elevate the missing divergence. Record both outcomes in the persona's
`transworld-identity/provenance.md`, and note any weight change they triggered. Only a set that clears
both gates gets assembled.


## Research audit log

`scores.json` is emitted by `scripts/score_elements.py`: version, input hash, scorer,
class priority, retained IDs and one decision per candidate with eligibility,
within-class rank and the reason. Preserve the candidates file and measured trial
records. Budget artifacts from `cluster_budget.py` remain separate calculations;
the admission scorer does not invent measurement or source evidence.
