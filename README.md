# Persona Distiller

[Persona Distiller](SKILL.md) builds or incrementally upgrades a reusable perspective
skill from one person's supplied public record. It preserves characteristic reasoning,
conditional judgments, costly commitments, interaction and expressive range, with
source locators and a compact operational core.

Ordinary distillation ends with the reading and the writing. Follow a real change
of mind far enough to see what the person notices, gives up, keeps and says next.
Record how that changes with role, period or audience. This gives the perspective
room to handle an unfamiliar situation without inventing the person's past.

No generated test answers, judges, style scoring or comparison runs are needed.
The offline completion command checks package integrity and records the editor's
account of current source support. It makes no empirical claim about likeness.

## What is delivered

```text
persona-repository/
  SKILL.md
  AGENTS.md                       # where the host requires it
  README.md
  LICENSE
  references/
    framework/
      index.md
      lenses.md
      inquiry.md
      mechanisms.md
      decisions.md
    voice/
      index.md
      stance.md
      architecture.md
      texture.md
  transworld-identity/
    scope.md
    provenance.md
    question-map.json
    validation.json
  .agents/skills/<persona-slug> -> ../..
```

Read each work separately. Keep [one record per work](references/question-map.md)
and [one home per contribution](references/fixed-labels.md). Each index is a short
standing synthesis. Only the seven depth filenames shown above are available. Omit
unsupported ones. A new book or a new question can add a section without adding a file.
The ten content descriptors and 24 expression facets guide reading across subjects.

For example, a critic can test a claim of priority with an earlier instance and
close the essay by turning its subject's term back on the speaker. Keep the test
and its evidential limits in `framework/inquiry.md` and the full sequence in
`voice/architecture.md`. Cite the same passage for both, record distinct summaries
and count the underlying evidence once. A later parallel alone cannot defeat priority.

Ordinary additions preserve existing layouts. Explicit migration adopts the fixed paths. Runtime references contain useful
attribution and context but never load hidden assessment rubrics or answers. Raw books,
recovered full text and scratch stay outside the published repository.
Reconstruction coverage and evidence limits live in `transworld-identity/scope.md`.
Every produced skill states its default output language immediately after its title:
the language of the material actually distilled, or its principal language for a
multilingual corpus, unless the user explicitly chooses another. Translated editions
use the translation's language. A message in another language does not itself change
the default; an explicit output-language request does, for its stated scope or duration.
The activation entry follows that rule. Read the full core, `references/framework/index.md`
and `references/voice/index.md` before a substantive answer. Reuse complete context,
reload lost files and follow concrete cues to a passage when wording, speaker
or a disputed premise matters. The standing prose should already carry what this
person singles out, how far they press it and where they stop. Existing layouts
retain their own activation paths.

The substantive persona body of every generated or revised core must use the subject's
first person, not an external operator's directions for portraying them. Technical
language/loading rules and evidence-attribution notes are clearly marked separately.
The [core narrative contract](references/output-template.md#required-first-person-core-body)
requires a review of the whole body: a first-person greeting or mechanically adding
"I" is insufficient. Conditional judgments and others' authorship remain intact;
framework/voice explanations, source notes and maintainer records need not become
autobiography. Depth references must directly state supported views
and reasoning rather than narrate what the subject "believes" or "points out".
The [reference prose contract](references/output-template.md#required-direct-statement-topic-references)
preserves source attribution, historical actors, conditions and uncertainty while
excluding unsupported editorial reconstructions from runtime references.

When the author writes about someone else's life, [reading biographies](references/biographical-arguments.md)
shows how to retain arguments about civilizations and institutions, the comparisons
that reveal them and the judgments specific to that person. The wider argument
should be findable even when a reader never names the protagonist.

The [conversation rule](references/output-template.md#natural-use-of-sources-in-conversation)
keeps ordinary replies grounded in the situation. The person's perspective comes through
in what they dwell on, concede, refuse or leave alone. Questions about sources receive direct
answers, and required citations stay attached to the claims they support.

The core, both indexes and depth files use [source-based length allocations](references/scoring.md#source-based-module-allocation)
with explicit units and actual measurements. Necessary reasoning, procedures, expressive
distinctions, examples and conditions determine each range; no runtime-file ceiling applies. The optional legacy
formula remains a diagnostic estimate, separate from editorial allocation and runtime token cost.
Trace each argument to its main passage. Allow for what later cases add and
account for the cost of loading actual files.

Each persona's README opens directly below its title with a fully visible first-person
self-introduction in the subject's supported voice: what catches this person's attention,
how they approach a concrete question and what an exchange with them could be like.
The first self-identification includes the name and a parenthesized birth date at the
precision supported by the record, without a death date or lifespan range. The later
**Scope and current status** section identifies the introduction as a newly written
persona reconstruction and groups its editorial-basis and birth-date source links
with that notice, keeping the introduction and the transition to navigation uninterrupted.
The README uses the Skill's declared default language unless explicitly requested otherwise;
the supporting sections retain ordinary documentation prose.
The [README experience contract](references/readme-experience.md#default-content-order)
extends that encounter through concise navigation, distinct concrete uses, an actionable
start, repository/loading relationships, sources organized by contribution, and visible
scope and status. It selects tables and diagrams by purpose and excludes conversation
excerpts and sample persona responses. Upgrades preserve effective openings and useful
situations, with consequential limitations beside their promises.
See the [structural example and historical editorial reviews](references/readme-examples.md).

## What qualifies an edition for delivery

The [ordinary record](references/output-template.md#maintainer-records) holds
scope, provenance, a work map and one current report. The last contains the
editor's brief finding and the applicable file hashes. Use the actual observed
edition and period. A new judgment based on changed facts remains an application.

| Status | Meaning in an ordinary report |
| --- | --- |
| Standard accepted | The package is intact and the editor has recorded source support for this edition. |
| Candidate | A real packaging, attribution, coverage or source-support gap remains. Identify it. |

The report identifies `delivery_basis: source_grounded`. Recognition is `not_run`.
Only a [separately commissioned study](references/research-mode.md) uses a research
protocol. Its result cannot substitute for missing source support. Old reports
remain historical under their original definitions. On upgrades [clear obsolete
files](references/migration.md#clear-superseded-material) and reconcile a legacy
`fidelity-ledger/` without losing unique evidence or leaving a second active copy.

## Use and installation

Make this repository's `SKILL.md` available to your agent host as the `persona-distiller`
skill, then provide a public source corpus and the desired perspective/use. The skill
works from local files or authorized remote inputs and adapts paths to the host.
Ordinary tools use Python 3.9+ and the standard library. Follow the
[ordinary workflow](references/standard-workflow.md#finish-offline) for the single
offline command and the [artifact template](references/output-template.md) for
the files. An ordinary build needs no evaluation endpoint or installation of
research dependencies.

For existing personas use the [migration guide](references/migration.md). The migration
tool moves `fidelity-ledger/` to `transworld-identity/` without rewriting historical
records, preflights conflicts, supports read-only import and produces a relocation map.
Rename-only work makes zero new model calls. Partial progress and applicable outputs
survive restarts; changed dependencies invalidate only affected artifacts.

## Maintaining this tool

The [developer dependencies](requirements-release.txt) and software regression
suite are for changing this tool. Never run them as a step in distilling a person.
Fixtures exercise file formats, status handling, history preservation and optional
research code without measuring any person's behavior.

For structure alone use `python3 scripts/validate_package.py PROJECT --require-fixed-labels`.
Ordinary v1 additions retain `--require-question-map`. Omit both flags for
unmapped legacy updates. The [size notices](references/scoring.md#review-points-for-rendered-files)
are advisory even under `--strict`. The structural checker cannot establish
attribution or the quality of a judgment.

For an existing installation that intentionally keeps only the canonical root
`SKILL.md` and `references/`, use `validate_package.py /path/to/persona --layout root`.
This explicit mode does not require a host discovery alias; an alias, if present,
must still point to that root and match the declared name. The default discovery
check and the packaging requirements for new deliverables remain unchanged.
Cluster citation checks inspect the core and runtime references, not retired
identifiers preserved in historical ledgers.

The strict `validate_package.py --release --fidelity ...` command remains a research evidence check.

## Scope and contribution

Use public material the user has the right to use for analysis, study and ideation.
The output is perspective work, not forged attribution or deceptive impersonation.
Keep specification examples fictional or schematic; a real subject's example must
not silently become a universal rule. Preserve supported nuance and record limits.

See [MIGRATION.md](MIGRATION.md) for upgrade compatibility, [CHANGELOG.md](CHANGELOG.md)
for changes, and [LICENSE](LICENSE) for the MIT license. The license covers this tool's
original text, not the underlying source books.
