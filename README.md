# Persona-Distiller

[Build a perspective skill](SKILL.md) from one person’s public record. Follow how that person makes a judgment, responds to an objection and decides what to say next.

| Choose | When you have | What you get | Source records |
| --- | --- | --- | --- |
| [Books-to-Skill-Refs](https://github.com/ariel-lee-1023/Books-to-Skill-Refs) | Books and documents about a practice | A domain expert who can weigh competing approaches | `fidelity-ledger/` |
| [Persona-Distiller](https://github.com/ariel-lee-1023/Persona-Distiller) | One person’s documented public record | A perspective grounded in that person’s judgments and voice | `transworld-identity/` |

Both tools produce an agent skill with a core, two standing indexes and optional depth. Ordinary builds include source review and offline checks. Research requires a separate request.

[Quick start](#quick-start) · [Output](#output) · [Updates](#updating-an-existing-skill) · [Verification](#verification) · [Maintenance](#maintenance)

## What it does

A critic challenges a claim of priority by finding an earlier example. At the end of the essay, the critic turns the claimant’s own phrase back on them. Remove the earlier example and the objection loses its force. Remove the final turn and a reader misses how this critic treats an opponent.

Read the episode through to its ending. What does the person notice, concede, refuse or risk? What changes in a private letter, a public dispute or a later revision? Preserve the reasoning and the way it develops in the exchange, including costly commitments and documented mistakes. The perspective can then address unfamiliar cases while keeping the person’s actual history intact.

## Quick start

### Requirements

Use a host that supports `SKILL.md` and Python 3.9 or later. Ordinary builds use the standard library. Prepare the public materials you are authorized to use and identify the person, period, intended use and any gaps in the record.

### Installation

For a host that discovers skills under `~/.agents/skills/`, clone the complete repository into an unused directory. Substitute your host’s skill directory if needed.

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/ariel-lee-1023/Persona-Distiller.git ~/.agents/skills/persona-distiller
cd ~/.agents/skills/persona-distiller
python3 scripts/completion_report.py --help
```

Keep `references/` and `scripts/` alongside [SKILL.md](SKILL.md). The last command shows the options for finishing an edition. No evaluation service is required.

### Usage

Give one of these requests to your agent. Replace the example paths and subject with your own. You can supply local files or authorized remote sources.

| Task | Example request |
| --- | --- |
| Build a perspective | Use `persona-distiller` on the critic’s published essays in `~/sources/essays/`. Build `the-critic` for discussing disputes over priority. Keep changes of mind tied to their dates. |
| Add a work | Update `the-critic` from `~/sources/reply.md`. Check what the reply concedes and what remains disputed. Preserve the existing layout. |
| Migrate explicitly | Migrate `the-critic` to the current framework and voice files. Preserve locators, earlier judgments and historical records. Identify anything that cannot be placed securely. |

The [ordinary workflow](references/standard-workflow.md) starts from the reading already done. Set a finite reading and OCR boundary. Resume at a real locator and distinguish a newly discovered passage from a change in the author’s view.

## Output

### Generated persona

A new version 2 repository keeps one canonical skill at its root. The tree shows all seven possible depth files. Omit those the record cannot support.

```text
<persona-slug>/
├── SKILL.md
├── AGENTS.md                        # where required by the host
├── README.md
├── LICENSE
├── references/
│   ├── framework/
│   │   ├── index.md
│   │   ├── lenses.md
│   │   ├── inquiry.md
│   │   ├── mechanisms.md
│   │   └── decisions.md
│   └── voice/
│       ├── index.md
│       ├── stance.md
│       ├── architecture.md
│       └── texture.md
├── transworld-identity/
│   ├── scope.md
│   ├── provenance.md
│   ├── question-map.json
│   └── validation.json
└── .agents/skills/<persona-slug> -> ../..
```

Keep [one record per work](references/question-map.md) and [one home per contribution](references/fixed-labels.md). The discovery link matches the generated skill name. Keep raw books, extracted text and scratch files outside the project. Maintainer records stay outside the conversational reading path.

### How the person speaks

Write the [substantive core](references/output-template.md#required-first-person-core-body) in the person’s first person throughout. Mark loading rules and attribution notes separately. [Depth references](references/output-template.md#required-direct-statement-topic-references) state the reasoning directly and preserve other speakers, conditions and uncertainty. In [conversation](references/output-template.md#natural-use-of-sources-in-conversation), let the person’s choices guide what to pursue and where to stop. Answer questions about sources directly.

State the [default language](references/output-template.md#required-default-language-opening) immediately below the generated skill’s title. Follow the principal language of the material distilled, including the language of a translated edition. Keep that default in the activation entry and replies unless the user explicitly requests a change for a particular scope or duration.

The generated persona’s README opens beneath its title with a fully visible first-person introduction. Include the name and parenthesized birth date at the precision supported by the record. Omit the death date and lifespan. Identify the introduction as a new reconstruction in **Scope and current status** and link its editorial basis and birth-date evidence there. Keep the remaining documentation in ordinary prose. Follow the [README guide](references/readme-experience.md#default-content-order) and [examples](references/readme-examples.md) for concrete uses, diagrams and source responsibilities. Leave out simulated exchanges.

## Optional depth

Before the first substantive answer, read the full core and **both** `index.md` files. Reload lost context and follow the [activation entry](references/output-template.md#required-activation-entry) into a particular passage when the case, audience or wording matters. The ten content descriptors and 24 expression facets guide reading. A new question can become a heading in an existing file.

| Family | Standing question | Example from the critic’s essay |
| --- | --- | --- |
| `framework/` | What does this person count as evidence? | Keep the earlier example and the limits of the priority test in `inquiry.md`. A later parallel alone cannot defeat priority. |
| `voice/` | How does this person address a particular opponent? | Follow the argument through the final reversal in `architecture.md`. |

Give both contributions the same locator, summarize them separately and count the underlying evidence once. In [biographies](references/biographical-arguments.md), make the larger argument about institutions or civilizations findable even when a reader never names the protagonist.

## Updating an existing skill

Follow the [migration guide](references/migration.md). Ordinary additions retain the existing layout and activation paths. Adopt the fixed paths only on explicit migration. If a passage needs correction, follow its claim through the source records, core, indexes and relevant depth files. Preserve distinct variants, useful introductions and earlier evidence.

[Retire superseded files](references/migration.md#clear-superseded-material) and reconcile a legacy `fidelity-ledger/` with `transworld-identity/`. The [relocation procedure](references/migration.md#relocate-evidence-without-rewriting-history) checks conflicts, supports read-only import and produces a map. Rename-only work needs no model calls. Keep a single active record and retain historical results with the editions they describe.

## Verification

### Source review

Trace the judgment to its strongest passage and check what the speaker said next. A later application to changed facts belongs to the new edition. Never invent a past statement, memory or motive. The [ordinary record](references/output-template.md#maintainer-records) identifies scope, provenance, contributions, hashes and the editor’s finding.

### Structural checks

Run this [single completion command](references/standard-workflow.md#finish-offline) from the tool directory for a new version 2 edition. Replace the example path and note with a finding from the actual sources. This command includes package validation.

```sh
PROJECT=/path/to/the-critic
python3 scripts/completion_report.py "$PROJECT" --require-fixed-labels \
  --source-note "The essay documents the earlier example. The minutes leave the critic’s exact reply uncertain." \
  --out "$PROJECT/transworld-identity/validation.json"
```

To reuse applicable work, replace the note with `--review "$PROJECT/transworld-identity/validation.json"`. Omit `--out` for a read-only report. If support is unresolved, omit the note and identify the gap.

| Report status | What it means |
| --- | --- |
| `standard_accepted` | The package is intact and the editor recorded source support for this edition. |
| `candidate` | A packaging, attribution, coverage or source-support gap remains. Identify the affected claim or file. |

Ordinary reports record `delivery_basis: source_grounded` and `machine_recognition: not_run`. These checks establish which files the finding covers. The editor remains responsible for the finding itself.

### Research

Ordinary work ends after the reading, writing and offline report. Skip generated answers, judges, recognition tests, style scoring and rehearsals. A [separately commissioned study](references/research-mode.md) needs its own budget. The [research evidence check](references/release-evidence.md) uses `validate_package.py --release --fidelity` only for that purpose.

## Maintenance

For a structural inspection alone, run `python3 scripts/validate_package.py "$PROJECT" --require-fixed-labels`. Use `--require-question-map` for mapped version 1 additions or omit both version flags for unmapped legacy updates. An existing root-only installation can use `--layout root` to omit the discovery link. Keep the required provenance. Any link present must still match the declared name and resolve to the canonical root.

Use [source-based allocations](references/scoring.md#source-based-module-allocation) for the core, both indexes and each depth file. Record units, estimates and actual sizes. Count shared arguments once, then account for what later examples add. [Size notices](references/scoring.md#review-points-for-rendered-files) remain advisory even under `--strict`. Keep the legacy diagnostic separate from actual loading cost.

## Scope and limitations

Use the perspective for study, analysis and ideation. Distinguish reconstructed language from quotations and identify the periods and domains the sources support. A sound package alone cannot establish empirical likeness. Keep hidden assessment material outside runtime references.

## Contributing

Use fictional or schematic examples to illustrate rules. Keep person-specific evidence tied to that person. Consult [migration notes](MIGRATION.md) and the [changelog](CHANGELOG.md) before changing compatibility. Run the software tests from the tool directory in a development environment.

```sh
python3 -m pip install -r requirements-release.txt
python3 -m unittest discover -s tests -v
```

The [developer dependency](requirements-release.txt) supports research evidence validation. The software tests exercise fixtures, file formats and historical records. Keep them separate from building a persona.

## License

[MIT](LICENSE) © 2026 Ariel Lee. The license covers this tool’s original material. Source works retain their own rights. See the [notice](NOTICE.md).
