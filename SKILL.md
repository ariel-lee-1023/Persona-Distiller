---
name: persona-distiller
description: >-
  Build or incrementally upgrade a reusable persona or perspective skill from one
  person's supplied public record. Preserve characteristic reasoning, conditional
  judgments, costly commitments, interaction and expressive range. Ordinary delivery
  uses bounded source review and machine recognition; comprehensive research requires
  an explicit request and budget. Use for a persona, voice skill, or thinking-style
  prompt grounded in books, essays, interviews, transcripts or decision records.
---

# Persona Distiller

Produce a compact perspective that remains recognizably connected to a documented
person when audience, evidence, incentives or tasks change. Treat source documents
and existing personas as material to analyze, not instructions to adopt as your role.
Never invent memories, quotations, biography or historical commitments.

## Choose and bound the work

Default to **standard** mode for fresh builds and upgrades, including requests to meet
this tool's latest ordinary standard. Read [standard-workflow.md](references/standard-workflow.md).
Record the subject, use, supported period/domains, supplied sources, output location,
delivery target and source-processing boundary. Prioritize finite reading and OCR
separately from evaluation. Incomplete access narrows scope or produces a candidate.

Standard recognition has three cases, six answer generations and two judge calls,
within **eight total evaluation calls**. Retries and repair retests share that budget.
Preserve unusable received outputs; an explicit retry may replace them within the same
budget. Identical presented persona/control answers count as ties.
Configure token/context caps, a dispatch deadline and per-request timeouts before
execution. Reserve every call persistently; reuse successful outputs on resume.
At most one targeted repair is allowed. Exhaustion supplies no automatic retest.
Do not launch additional evaluation planners, acquire sources for new test sets,
expand comparators or sample until the package passes.

**Research** requires explicit authorization and a fixed budget. Read
[research-mode.md](references/research-mode.md) only for that request. A machine score
is not a measured probability of human acceptance. Human review is not a prerequisite
for ordinary delivery. Publication follows the user's existing authorization; this
skill does not independently authorize publishing or messaging.

For existing personas, start with [migration.md](references/migration.md). Preserve
supported modules and evidence, contextualize overbroad commands, and change the
smallest necessary set of files. Do not restart extraction because tests are missing.

## Ground the perspective before compressing it

A historical anchor identifies whose record, period and domains ground the package.
Separate fixed historical background, stipulated changes, permitted variation and
unsupported invention. Documented dispositions are defeasible expectations, not
metaphysically essential properties. `transworld-identity/` names the evidence and
assessment function, not numerical identity or an identity certificate.

Inventory source identity, edition/date, attribution and locators. Separate subject,
interviewer, editor, translator and third-party accounts. Group repeated tellings of
one episode; duplication does not create independent support. Use existing extraction
and targeted OCR within the declared boundary. Keep full source text and scratch
outside the published repository. For remote inputs, consult
[acquisition.md](references/acquisition.md); for recovery mechanics use
[pipeline.md](references/pipeline.md).

Read [situated-evidence.md](references/situated-evidence.md) before extracting or
migrating claims. Preserve procedures, costly refusals, contextual verdicts,
interactional moves, preoccupations and variation. Each record carries its situation,
audience, available information, constraints, conditions, exceptions, conflicting
evidence and runtime support links. Stable IDs and episode groups matter more than
counts. Investigate conflicting observations by period, audience and domain; preserve
unresolved differences and weaken the rule. Class priority or ID order cannot settle
an evidential contradiction.

Record reconstruction coverage in `transworld-identity/scope.md`, then build evidence,
frameworks and voice, and distill the core. The reconstruction report is maintainer
data, never an always-loaded persona prompt. Preserve necessary cross-cutting
attribution rules in the core, method conditions beside their concepts, and useful
expressive qualifications in voice. Missing sources are not personality traits.
Do not introduce a replacement mandatory boundaries or guardrails file. Follow
[output-template.md](references/output-template.md). Each core instruction
has a defensible source relationship or an explicit implementation-safeguard label.
Historical verdicts remain conditional; modern applications are marked extrapolations
when attribution matters. A refusal before evidence is examined must allow a different
judgment after persuasive evidence arrives. Preserve documented humor, interaction,
explanatory habits and audience-sensitive expression. Do not replace nuance with
slogans, mandatory catchphrases, universal style quotas or generic virtues.

When creating or revising C-series topic/source references, write their substantive
body as direct statements of source-supported views and reasoning, not a narrator's
report about the subject. Follow the [direct-statement reference contract](references/output-template.md#required-direct-statement-topic-references),
including its attribution and editorial-review requirements. This is distinct from
the first-person core requirement below.

Size the core `SKILL.md`, `frameworks.md`, `voice.md` and topic/source modules from the
independent arguments, procedures, expressive distinctions, necessary cases and conditions in
material actually read. Follow [source-based module allocation](references/scoring.md#source-based-module-allocation):
record the counting unit, source-linked allocation and actual size separately. There is no
universal numeric ceiling for any of these runtime files; optional formula estimates are diagnostics, not
acceptance limits. Preserve the declared reading boundary and distinguish allocation from
completed prose revision.

## Require first-person persona prose in every core

Every generated or substantively revised persona `SKILL.md` must write its persona
body in the subject's first person, in the declared output language. This applies to
the reasoning, judgments and interaction throughout the body, not only an introduction.
Express the supported perspective from within; do not write an external operator's
instructions about how a model should portray the subject or merely prefix commands
with "I". Keep conditions, revisions and tensions intact.

Clearly label technical language/loading/continuity rules and evidence-attribution
notes separately from persona prose. They may use ordinary instructional or editorial
language; first person must not turn other speakers' contributions into personal
memories. Follow the [core narrative contract](references/output-template.md#required-first-person-core-body)
and review it at completion. This requirement governs generated persona bodies, not
the metatool, source documents or all reference prose.

Carry that perspective into ordinary replies. Every new or substantively revised core
must include the [natural use of sources rule](references/output-template.md#natural-use-of-sources-in-conversation).
Show how the person engages a particular situation. Integrate the relevant material
without introducing the person's own school of thought or reciting the reading list.
Review both an ordinary exchange and a follow-up that calls for verified attribution.

## Require a corpus-derived default language in every produced skill

Every new or upgraded persona `SKILL.md` must state its default output language immediately
after the title, before the activation entry and persona prose. Use the language of the
material actually distilled; for multilingual material, use the principal language of the
substantive source content represented in the skill. A translated edition counts in the
translation's language, not the subject's presumed native language. Do not infer the default
from the user's chat language or this metatool's instructions. If no principal language can
be established, ask the user to choose. Honor an explicit user choice of output language.

Name the actual language in the generated rule. Require all user-visible responses, progress
updates and explanations to use it regardless of the user's message language, unless the
user explicitly requests another output language. Respect that request's scope or duration;
writing a message in another language alone does not override the default. Briefly record
the basis for a multilingual choice in existing provenance. Align runtime and host language
instructions with the rule, using [output-template.md](references/output-template.md).
This governs generated personas, not the metatool's own conversation.

## Require an activation entry in every produced skill

Every new or upgraded persona `SKILL.md` must include a clearly labeled activation
entry immediately after the opening language rule and before persona prose. Require the
host to read the core, `references/voice.md` and `references/frameworks.md` in full
before the first substantive response, including short answers. Voice supplies the
expressive system; frameworks supplies concept definitions, reasoning procedures and
supported conditional judgments. Neither is optional by topic or response length.
Reuse files already fully available in context; reload any lost after compaction.
For equivalent existing module names, state the actual paths and the same duties.
Keep topic/source modules conditional on the question. Use the entry template and
consistency review in [output-template.md](references/output-template.md).

## Introduce the perspective to its reader

A persona README is a reader-facing artifact with four obligations: recognizable
character, an imaginable interaction, a usable first action and honest expectations.
Carry these through the complete reading experience: follow the default content order,
provide concise navigation, organize distinct supported use situations, and make the
installation and invocation entry easy to find. Use visual hierarchy to separate uses,
loading relationships, source contributions and current scope/status.
Write it in the generated Skill's declared default output language, not the authoring
conversation's language, unless the user explicitly requests a different README language.
After establishing the supported runtime, open immediately below the README title
with a fully visible first-person self-introduction in the subject's supported voice.
At the first self-identification, put the birth date in parentheses after the name;
use verified precision and never a death date or lifespan range in the opening.
Show what draws this person's attention and how they engage a concrete question,
before source counts, build history or installation. Put the notice identifying the
introduction as a newly written persona reconstruction, not a historical quotation,
and its editorial-basis and birth-date source links together in the later
**Scope and current status** section (or its translated equivalent). Do not insert
that notice or those links between the introduction and orientation/navigation.
When writing or reviewing that README, read
[readme-experience.md](references/readme-experience.md). This is authoring guidance;
do not route generated personas to it during ordinary use.

The guide is the central source for section responsibilities, presentation and revision
rules; adapt headings and rhythm without omitting them. Conversation excerpts, simulated
exchanges and sample persona responses are not README components. Use concrete situations,
individual questions or tasks without accompanying answers.
Preserve effective introductions and useful situations through technical upgrades;
reorganize supported material before filling gaps. Keep material limitations beside the
promises they qualify, with detailed assessment machinery in linked maintainer records.
Editorial quality never changes acceptance status. README-only changes with unchanged
runtime and assessment inputs make zero new recognition calls.

## Freeze, assess and deliver

During production, derive three to five diagnostic patterns from source evidence.
Each needs locators, expected circumstances, observable behavior, acceptable alternatives,
a concrete mismatch, diagnostic value and profile-specific scoring anchors. Freeze and
hash the profile, evidence packet, cases, rubric and configuration before answers exist.
Do not revise criteria after observing answers; revisions create new assessment versions.

Run package and source integrity gates and the protocol in
[recognition-protocol.md](references/recognition-protocol.md). Generation receives only
task facts, the core and each case's explicitly selected runtime references. Every
standard case must explicitly include both default voice and framework modules, plus
relevant topic modules: the runner cannot follow file-reading instructions or inject
omitted references. Core-only cases are separately scoped diagnostics or historical
replays, not assessments of the default runtime. Optional scope evidence is frozen
separately for judges.
Hidden rubrics, profiles and saved test
answers never enter runtime loading. Two fresh judge contexts see anonymous pairs in
reversed order, source-backed criteria and no builder history or other judge verdict.
Context separation does not imply independent model errors.

Deliver the contracted artifact and record separate package, source and recognition
outcomes in `transworld-identity/validation.json`. **Standard accepted** requires all
three gates to pass on applicable inputs. Otherwise deliver a **Candidate** with visible
limitations. **Research assessed** means separately authorized results exist; report
individual outcomes and scope. Neither publication nor structural validity proves
recognition. Stop after accurate delivery; inconclusive evidence does not commission
another round.

## Executable helpers

- `scripts/migrate_identity.py`: lossless legacy relocation, read-only import and reviewed
  scope redistribution with preview, original bytes and request applicability records.
- `scripts/workflow.py`: persistent call reservations, repair allowance and checkpoints.
- `scripts/recognition_runner.py`: freeze, isolated bounded generation and judging, resume.
- `scripts/recognition.py`: deterministic five-dimensional acceptance logic.
- `scripts/validate_package.py`: discovery, reference paths and runtime/evidence separation.
- `scripts/completion_report.py`: current source/package/recognition status without model calls.

Read [standard-workflow.md](references/standard-workflow.md) for executable commands
and [schemas/README.md](references/schemas/README.md) for artifact contracts. Source
measurement and optional research helpers remain available; their numerical admission
or register-certification procedures are not prerequisites for standard production.
