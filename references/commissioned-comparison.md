# Commissioned recognition only

Open this procedure only for a separately authorized, budgeted comparison. Stop
here for ordinary builds, upgrades, publication and interrupted persona work.
See [ordinary completion](standard-workflow.md#finish-offline). The word
`standard` in historical scripts and case formats denotes the bounded experiment.
Its three-result verdict applies only to that experiment.

## Prepare a study

Prepare a JSON plan using [recognition-plan.schema.json](schemas/recognition-plan.schema.json).
Its `contract` records subject, intended use, supported `period_domains`, supplied sources,
relative output location, delivery target and `source_boundary`: priority materials,
finite `reading_units` and `ocr_pages`. In provenance explain what a reading unit means
and record actual use. A schema-valid schematic example can be generated locally:

```bash
python3 scripts/recognition_runner.py example-plan --out /path/to/work/plan.json
```

Replace the fictional evidence, cases and diagnostic patterns with the actual bounded
production findings. Do not run the example as an empirical persona assessment.
The plan holds three cases in order (characteristic, changed_condition, interpersonal),
situated evidence and three to five source-backed patterns with anchors 0..4.
New plans declare `structure_revision: 2`. This concerns the assessment layout
and is independent of the reading map version. The runner supplies the full core.
For fixed labels, list `references/framework/index.md` and `references/voice/index.md`
explicitly in each case's `references`, then add the relevant depth files. Across
three cases include at least one depth file from each populated side. The runner
only reads the named files. A declaration in `runtime_routes` does not load anything.
Keep any such paths consistent with the indexes. Use `validate_package.py PROJECT --require-fixed-labels --plan PLAN` for this study before freezing.

For earlier layouts list the actual standing paths in every standard case and
include relevant topic files. Preserve historical inputs on replay. The older
core-only diagnostic option `[]` does not qualify for a fixed-label assessment.
Remove a legacy `runtime_routes.scope` only after reviewing and redistributing its
content under the migration procedure. No scope file loads automatically.

An optional `assessment_scope: "transworld-identity/scope.md"` includes that account
only in judge evidence. Freeze its actual content and separate hash. It never enters
persona or control context. Both conditions receive the same scenario facts.
Missing revision metadata identifies a legacy plan for inspection. `--legacy-replay`
explicitly preserves the old injection protocol in historical experiments; it is not
an upgrade or a default for new builds. Frozen historical plans and reports stay intact.

`generation` configures the user's authorized chat-completions endpoint URL, generator
model, two judge models, temperature, answer/judge output-token caps, input-token limit,
per-request timeout, fixed Unix `deadline`, and `max_words: 250`. Prefer a different
judge model when available within budget; same-model fresh contexts remain valid with
the dependence recorded. Input limits use UTF-8 bytes as a conservative token bound.
The word check counts CJK characters individually; this conservative bound may require
shorter CJK responses. Endpoint credentials use `PERSONA_API_KEY`, never a saved key.

## Initialize once, freeze before answers

Prepare a workflow plan that adds `scope`, `affected_modules`, `operation` (`new` or
`upgrade`) and `change_type` (`content` or `formatting`) to the recognition plan.
Paths are relative to the actual runtime root. Store the SQLite workflow in private
scratch; its resumable prompts/runtime snapshots may include machine-local paths.
Publish the portable run artifacts and validation summary, not the scratch database.

```bash
python3 scripts/workflow.py init /path/to/work/workflow.sqlite \
  --runtime /path/to/persona --plan /path/to/work/plan.json
python3 scripts/recognition_runner.py freeze --runtime /path/to/persona \
  --plan /path/to/work/plan.json --workflow /path/to/work/workflow.sqlite \
  --run /path/to/persona/transworld-identity/runs/build-01
python3 scripts/recognition_runner.py run --workflow /path/to/work/workflow.sqlite \
  --run /path/to/persona/transworld-identity/runs/build-01
```

Initialization is exclusive; never reset consumption by replacing the database.
Freeze persists actual runtime/module, profile, source-packet, scenario, rubric and
configuration hashes, with a hash manifest. It creates evidence/profile documents if
absent; existing evidence must match the plan. A supplied profile document is also
frozen and given to judges. Confirm its consistency with the structured profile.
Changing criteria or runtime needs a new run directory, preserving the previous one.

The runner uses six fresh generation contexts with equal task facts, no tools and a
250-word limit backed by output-token caps. The generic control is instructed to answer
competently and sees no persona. Neither receives profile/rubric/test answers. Two fresh
judges see all anonymous pairs in reversed order, frozen evidence and rubric. All output
and scoring details are in [recognition-protocol.md](recognition-protocol.md).

## Budget, failure and reuse

Eight calls total includes retries, delegated calls and repair retests. Reserve a slot
persistently before dispatch. Failed or interrupted reservations remain charged.
Received responses persist immediately. Receipt and content usability are separate:
`output_usable` is unknown until validation, then true or false. Malformed or overlong
responses remain in the original charged call records and are excluded from reuse. A process timeout terminates its HTTP child. Deadline expiry
prevents new dispatch and bounds pending calls; never label an interrupted call complete.
Do not launch extra evaluation planning agents.

Resume the same `run` command; successful matching outputs are reused, not regenerated.
A lost JSON mirror is recovered from the persistent completed call. Use `--retry` only
for inspected failed/missing or unusable attempts within remaining budget. It also
replaces malformed judge JSON or invalid required judge fields, while preserving their
original records under `runs/<id>/attempts/` with hashes and relocation metadata.
At most one replacement per affected item is dispatched per explicit retry invocation;
newly invalid outputs stop that item. A valid failing or inconclusive judgment is usable
and is not resampled by `--retry`. Replacing an invalid response may leave too little
budget to finish recognition; report the remaining gap. There is at most one
repair pass (`workflow.py repair WORKFLOW`), with no extra calls. Once eight are consumed,
record the correction and stale results, then deliver the actual status. Additional
calls need explicit fixed-budget authorization; `authorize-more` records that authorization
without erasing consumption. A deadline extension must also be explicitly configured.

For later separately contracted work, initialize its own ledger and import matching
successful records with `workflow.py import-calls WORKFLOW --source PRIOR_WORKFLOW`.
Imports retain source database hash and call IDs, and are not new calls. Exact request
fingerprints decide reuse. Runtime/scenario/generation changes invalidate affected
answers; profile/rubric/evidence changes invalidate judgments, while unchanged answers
survive. Unrelated unloaded modules do not invalidate answers. A rename-only migration
uses no new generations and records applicability of historical results.

## Report the separate result

Read the [comparison protocol](recognition-protocol.md). Use the same workflow and
the frozen run. Record source support as for an ordinary edition. For example,
reuse a current source review with these extra flags on the reporting command.

```bash
python3 scripts/completion_report.py PROJECT --review PROJECT/transworld-identity/validation.json \
  --workflow WORKFLOW --run PROJECT/transworld-identity/runs/RUN_ID \
  --out PROJECT/transworld-identity/commissioned-validation.json
```

This reads saved results without dispatch. The commissioned report includes
`source_grounded_status` independently of its comparison verdict. Missing or
failed recognition affects the requested comparison alone. Report observed facts,
dependencies, usage, failure and uncertainty. Preserve previous artifacts. Never
treat a historical result as evidence about changed inputs or a probability of
human acceptance. Do not replace the ordinary edition report with this result.
