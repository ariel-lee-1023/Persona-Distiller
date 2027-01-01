# Ordinary distillation and delivery

For new builds, updates, migrations and resumed work, read the sources, distill
the perspective and deliver. **Skip persona testing entirely**, including private
rehearsals, new questions, answer pairs, judges, style metrics and self-grading.
No evaluation plan, profile, database, comparison budget or separate reviewer.
This also applies to an older checklist that still has trials waiting. A request
to finish, validate, upgrade or publish a persona stays on this path.

## Start from the reading already done

Identify the person, intended use, destination, supported periods and domains,
materials, editions and reading/OCR boundary. Keep raw sources in the source
collection and private work in scratch. For an existing repository, follow
[migration](migration.md), preserve usable work and resume at the last real
locator. A changed tool alone never warrants rereading the corpus.

**Resume from the source.** When reporting a finding in progress or handing it
off, keep the passage location, the action judged and the direction of the
judgment. Distinguish a new discovery by the editor from a change in the author.
On resuming, reopen the relevant passage before generalizing from a summary.
If new material challenges an earlier reading, compare the originals. Search
by activity as well as name, including related material filed under other
functions. Carry unresolved gaps forward.

**Repair the same episode wherever it guides a reply.** For a reported or
newly discovered error, [start at the affected sentence](migration.md#repair-a-known-passage).
Follow its locator, distinctive wording and links through the existing reading
records, core, both indexes and linked sections. Correct affected summaries
and destinations together. Merge superseded duplicates while preserving
distinct contributions, genuine variants, original sources and historical
snapshots. Leave unrelated work intact.

## Write from encounters in the source

**Read past the memorable line.** With the original open,
[follow the speaker](situated-evidence.md#stay-through-the-turn) through the
conclusion or return to the story. Keep the expressive move in voice and any
independent argument in framework. Give both the same source locator when
they share a passage. In [biographies](biographical-arguments.md), follow an
argument about society even after the protagonist disappears from view.

**File by function, [divide by occasion](fixed-labels.md#choose-headings-by-occasion).**
Separate remarks that depend on different listeners, disputes or purposes. Link the
turns of the same dispute wherever they occur. Keep decisive wording with the
judgment. Update the [work map](question-map.md) as you go, including partial
readings and omissions. Keep v1 or unmapped layouts on ordinary additions.

**Read the shortened passage in place.** Write the
[core and both indexes](output-template.md) from the original and
[check what your connecting words add](fixed-labels.md#keep-the-person-present-across-both-indexes).
Would a reader stopping here know who said what to whom, what prompted the
extra sentence and what the speaker finally claimed or left open? Restore the details that
carry the meaning and force. Leave unknown motives open. In the existing
[allocation](scoring.md#source-based-module-allocation) cut repeated advice first.
Leave sound passages intact. Align language, activation and host paths.
Write the [README](readme-experience.md) from the result.
A README-only edit leaves distillation closed. Never generate sample replies.

## Finish offline

Finish [the ordinary records](output-template.md#maintainer-records) and
[retire superseded files](migration.md#clear-superseded-material) during the same
edit. For new or explicitly migrated v2 projects, run one command from the tool
directory. Replace the illustrative note with the actual finding for this edition.

```bash
python3 scripts/completion_report.py PROJECT --require-fixed-labels \
  --source-note "The essay at §3 supports the distinction between priority and influence. The edited minutes preserve the objection but leave the speaker's wording uncertain." \
  --out PROJECT/transworld-identity/validation.json
```

This includes local package validation. There is no second validation pass.
For v1 use `--require-question-map` instead. For an unmapped legacy update omit
both flags. Use `--layout root` only for an existing root-only installation.
For structure alone `scripts/validate_package.py PROJECT --require-fixed-labels`
is sufficient. Size notices are advisory. File structure and hashes can show
which materials a statement covers. The editor is responsible for its truth.

- **New source note.** Give one concise finding about the actual evidence and
  limits supporting the current core, indexes and populated files. Rely on the
  work map, scope and provenance already written. The command binds the note
  to those files automatically. No additional form, per-claim matrix or hash entry.
- **Reuse.** Replace `--source-note "…"` with `--review PROJECT/transworld-identity/validation.json`
  to reuse current editorial work explicitly. A prior detailed source review can
  also be supplied directly if its original evidence still exists. Reuse checks
  coverage, references and file hashes. After a substantive change, revisit the
  affected material, retain unaffected work and give an up-to-date conclusion.
- **Gap.** Omit the note when support remains unresolved. Name a confirmed error
  with `--source-defect "…"`. Correct or narrow unsupported claims within scope.
  Leave absent material visibly absent. Omit `--out` for a read-only report.
  The script preserves previous report bytes in `history/` on replacement.

`delivery_basis: source_grounded` requires intact packaging and current editorial
support for `standard_accepted`. Otherwise report `candidate` and the actual gap.
A narrower supported edition can be complete if the requested scope permits it.
Do not shrink a requested full reading to claim completion. Every ordinary report
records `machine_recognition: not_run` for this operation, regardless of old runs.
Keep historic verdicts tied to their original revisions. No automatic promotion
or demotion. A separate [commissioned study](research-mode.md) cannot change
ordinary readiness by its score. If a real attribution defect is documented,
resolve the underlying defect independently of any score.

Report what was read, what the edition gained and the limitations that affect use.
Update only the corresponding README passages. Deliver within existing publication
authority and stop. No behavior or human recognition has been measured.
