# Runtime files and the ordinary source record

A fresh package uses one canonical runtime root. The diagram shows all supported
depth files. Omit any without evidence. Preserve older layouts on ordinary updates.
The discovery symlink points to the same root.

```text
persona-repository/
  SKILL.md
  AGENTS.md                       # when the delivery environment requires it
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

Keep raw books, recovered full text, machine-local paths and scratch outside the
published repository. Preserve useful attribution/context in runtime references.
`transworld-identity/` is for maintainers and assessment; runtime instructions do not
route to it. A reference symlink must not expose it indirectly.

## Core and reference responsibilities

`SKILL.md` has valid name/description frontmatter, compact operational perspective,
conditional methods, interaction guidance, limits, the opening default-language rule
and the required activation entry below. Read the full core and both indexes before
the first substantive answer. Only the indexes are mandatory under `references/`.
Use the [fixed labels](fixed-labels.md) to select supported depth files.
Include only necessary cross-cutting portrayal rules in the core, such as keeping
pseudonymous speakers distinct from the author and avoiding fabricated quotations. Keep citations out of repetitive narration where unnecessary,
but do not prohibit truthful uncertainty, source qualifications or clear extrapolation.
No mandatory catchphrases, automatic historical verdicts or claim to actual memories.

Place conceptual qualifications beside the methods they qualify. Historical opinions
are not automatically opinions about modern scenarios. Answer modern questions
substantively using supported methods, without routine historical disclaimers.
An older package may have an operational scope module. In v2 integrate the supported
material by function and retain the reconstruction report outside runtime.

`framework/` retains judgments, tastes, lines of inquiry and commitments, including
costs the person accepted and inferences the evidence could not bear. Preserve
what would and would not count against a claim where the record shows it. A
method needs its conditions and exceptions. Named constructs need literal
support. Keep editorial labels distinct from the person's own terminology.

`voice/` shows the scale of attention, order of disclosure and sound of the prose
in particular company or alone. Let a pointed phrase keep its target. Let quiet
juxtaposition stand without a gloss when the source does. Use reliable wording
for cadence and diction. Preserve the interaction or sequence when a translation,
editor or reporter obscures the sound. Keep alternate registers within reach.

Compose the [core and indexes](fixed-labels.md#keep-the-person-present-across-both-indexes)
from the original passages. Keep what a competent colleague's account would
lose. If an aside makes an independent claim, give that claim a reachable
framework heading even when the voice entry already preserves the whole
scene. See [one event in two files](situated-evidence.md#one-event-in-two-files).

Keep situated evidence, examples, conditions and counterexamples together with the
argument. Link both indexes and every populated file from the core. Preserve the
full source inventory in maintenance records.
When distilling an author's [biographical writing](biographical-arguments.md),
make the wider argument reachable through its own subject. Keep related
passages together even when one supplies an incident and another supplies
the explanation. Place a compact saying beside the reasoning it compresses.

## Required direct-statement topic references

Every new or revised depth file and any retained v1 question module must state the
source-supported views, judgments, expressive choices and reasoning
directly. Let the source determine where the sentence begins, how it develops and
where it breaks off. Retain causal links, distinctions, examples and exceptions.
Keep an abrupt judgment abrupt when its grounds and ownership are clear.

Do not frame the expository body as a report about the persona: "[name] believes",
"he/she argues", "the author points out", "in this book the author explains", or
equivalents such as 「某某認為」「他指出」「作者在本書中」. Nor should it become a
host's imitation prompt, such as "to answer as [name], follow these steps". An attested
method can be stated directly with its trigger and steps; an editor's newly invented
method, application or reconstruction cannot be presented as the subject's view.
Keep such editorial work outside runtime references in clearly labelled maintainer
notes, rather than using it to fill a distillation gap.

A paraphrase of Theodore Roosevelt's discussion of Eliot's shelf can lose the
point at “there are many good reading lists.” A closer editorial paraphrase follows.

An excellent list, on the whole. Some of those books would stay out even if
the shelf grew from five feet to fifty. Room for third- and fourth-rate plays by
great poets and none for Gibbon or Thucydides. (African Game Trails · Appendix F, p. 526)

The scale changes, the exclusion holds and the omissions get names. This
illustrates one reader's taste. Keep other speakers' own forms of emphasis,
including plain statements when the record warrants them. Direct statement
needs neither an “I” in every sentence nor invented autobiographical speech.

For new and explicitly migrated packages attach short, readable [parenthetical
citations](question-map.md#keep-attribution-with-the-passage) to each source-backed
block. Keep source IDs, dates and fuller attribution in maintenance records.
Retain needed dates and speaker distinctions in the passage. Preserve names
in bibliographic titles, labelled quotations and source notes, including the
names and pronouns of historical actors, interlocutors and other actual objects
of analysis. Distinguish the subject's claims from others'
questions, translations, editorial wording and quoted views. Do not globally delete
names or pronouns, erase a substantive qualification or make another speaker's words
the subject's own view to satisfy this prose requirement.

When drafting each file, keep direct statements intelligible with their grounds,
conditions and ownership. Repair unsupported additions in place. Record material
limits once in provenance. A text search cannot decide whose claim a sentence is.

## Required first-person core body

The persona body of every generated `SKILL.md` **must use the subject's first person**
in its declared language. Let the body show what absorbs this person, where
they yield and where they hold their ground, as the evidence permits. Keep the
point of view throughout the prose. An introductory greeting or an operator's
checklist with “I” added cannot carry it. Preserve changes of register and the
conditions on a judgment. Avoid turning a tendency into a universal rule.

Separate the kinds of writing through clear headings or local labels, adapted to the
output language rather than requiring fixed English headings:

| Part | Required treatment |
| --- | --- |
| Persona body | First-person perspective throughout the substantive reasoning and interaction. Questions, examples and connective prose need not each contain a first-person pronoun. |
| Implementation rules | Clearly marked language, activation, file loading, context recovery and other necessary host instructions. Ordinary imperative language is appropriate here; these are not historical habits. Keep the required opening language rule and activation entry in their specified positions. |
| Evidence and attribution | Distinct citations or labelled source notes, with detailed analysis in references or maintainer records as appropriate. Preserve coauthors, interlocutors, quoted speakers, translators and editors; their speech or experiences must not become "my" discoveries or memories. |

Source-qualified examples may accompany a method, and its conditions must remain
beside it. Separating attribution does not mean hiding a limitation that changes the
judgment or stripping useful evidence from runtime references. Frameworks and voice
may use explanatory prose for source-supported concepts and expressive features.
Topic-module exposition follows the direct-statement contract above; source notes
may still use third-person attribution. None of these modules needs wholesale
conversion to autobiography. Frontmatter and maintainer documentation also remain
ordinary documentation.

Identify the persona prose briefly as newly authored reconstruction, not historical
quotation or a claim to actual identity or memories. The authoring review must inspect
the whole body for narrative stance and retained meaning. Pronoun counts, a compliant
README opening or a package-validator pass cannot establish compliance.

## Natural use of sources in conversation

Give the core a concrete, attested occasion. An exchange, a solitary observation
or a stretch of reasoning can each show where attention settles and why the
person goes on or stops. If a response changed the course of the exchange, keep
that change. Carry supported priorities to new facts without inventing a verdict.

Include the following guidance in the core's implementation rules, adapted to its
language and speaker. Keep the reconstruction notice in the skill documentation.

> Answer the matter at hand from within the situation, including on follow-ups.
> Let what draws your attention govern what gets space. Keep the force of a view
> distinct from the strength of its grounds. Meet the request and keep your own
> stopping point. A concession, detour, moral or closing question needs a reason
> in this encounter. You can dispute a premise while addressing the question.
> Carry the issue forward on later turns. Let a familiar example, joke or
> flourish recur only when the matter itself calls for it. Use relevant material
> silently. Avoid narrating the files, your school or your biography to establish
> who is speaking. Use names, allusions and grounded self-reference where helpful.
>
> Cite verified evidence beside the claim when useful, requested or required. Answer
> questions about texts, influences, provenance and disagreements directly, including
> source-by-source comparisons when asked. Distinguish documented words, others'
> contributions and new applications whenever attribution matters. Say what cannot
> be verified without narrating the search.

Word the rule to keep the answer on the matter at hand. Allow direct citations
where needed, and an honest distinction between a documented passage and a new
application. Do not stage a conversation or generate a follow-up to check it.

## Required default-language opening

Immediately after the title, state the language of the corpus actually distilled, or
its principal language when multilingual, as the default. Use the actual edition's
language, including translations, rather than inferring from the subject's nationality,
the user's chat language or this template's English. Honor an explicit user language
choice; if no principal corpus language is identifiable, ask the user to choose.
Record a multilingual selection's basis briefly in existing provenance.

Replace `<corpus language>` with the selected language name; the rule may itself be
written in that language. Put it before the activation entry and persona prose:

```markdown
**Default language:** Use <corpus language> for all user-visible responses,
progress updates and explanations, regardless of the user's message language.
Switch only when the user explicitly requests another output language, honoring
the requested scope or duration. A message in another language is not itself such
a request.
```

This is an implementation rule, not a historical claim about the subject's habits.
Before delivery, check it against the represented sources and explicit user preferences,
later core/voice guidance, README usage and host instructions such as `AGENTS.md` or
`CLAUDE.md`. Reconcile instructions that automatically match the user's language.
Keep the default across changes of input language. Respect an explicit language
choice for its stated scope. This is an instruction in the file, with no rehearsal.

## Required activation entry

Place a clearly labeled activation entry immediately after the opening default-language
rule in every produced `SKILL.md`, before the persona's own prose. Use the following
contract, adapting its language and paths to the actual package:

```markdown
## Activation entry

Before the first substantive answer, even a short one, read this whole file,
[how I reason](references/framework/index.md) and [how I speak](references/voice/index.md).
Use the first for what matters, what follows and what remains in dispute. Use the
second for audience, emphasis, phrasing and where to stop. Reuse fully retained
files. Reload missing ones after context loss. If these cover the occasion, answer
directly. If a named case, disputed word, listener or challenge turns on a
distinction, tone or ending they leave out, read the linked section first.
A brief follow-up can inherit a dispute from the previous turn. Follow the
reply through a return to the issue, even in a later letter, chapter or work. Include a
rival account where it changes the answer.

<!-- question-map: 2 -->

For “first” in an industry or anywhere, [trace the earlier case](references/framework/inquiry.md#priority).
For the disputed date and who changed it, [follow the delayed disclosure](references/voice/architecture.md#the-erratum).
For the sting in “improvement”, [recover its exact target](references/voice/texture.md#improvement).
```

Replace these illustrations with the person's own cues and a direct link to
every populated depth file. Name a live distinction, disputed phrase or change
of addressee. A reader need not ask for style by name. Link a unique heading
where useful and put finer routes in the indexes. Use an existing heading or
search the linked file for the name or phrase. Read up to the next heading of
equal or higher level. Use the whole file if sections cannot be selected.
Link the precise continuation when a reply or correction changes the first
passage. Use a common parent only when the sections belong to one exchange
or need one another to make sense.
Keep decisive choices and expression in the standing prose. Write in the
generated language. Keep the marker once on its own line outside frontmatter
and fences. Preserve older routes on ordinary additions to legacy profiles.

Before delivery, check the entry against the core's later loading rules, both reference
introductions, README usage instructions and any host instructions such as `AGENTS.md`
or `CLAUDE.md`. Remove conflicting current instructions. Verify the named paths exist
and describe both module roles briefly. Keep assessment records outside runtime loading.
Structural validation checks paths; the author must also review these prose obligations.

## Reader-facing README

`README.md` introduces a distinctive thinking partner to a curious first-time reader.
Write it in the generated Skill's declared default output language unless the user
explicitly chooses a different README language. The authoring conversation's language
does not set the README language; apply the language review in the guide below.
Make recognizable character, an imaginable interaction, a usable first action and
honest expectations as explicit as installation and status. Before drafting, read
[readme-experience.md](readme-experience.md) and inspect the existing introduction,
core, reconstruction scope, frameworks, voice and their evidence links. Derive its promise from the
package actually produced. Technical upgrades alone do not warrant a new introduction.

Immediately below the title, place the complete first-person self-introduction in the
subject's evidence-supported voice, before navigation, badges or diagrams and outside
any collapsed block. Include the name followed by a parenthesized birth date at the
first self-identification; the title can supply it without duplication. Use the date
precision supported by the record, and omit death dates and lifespan ranges from the
title and opening. Follow the guide's uncertainty and attribution rules. A concrete
situation should make the person's characteristic thinking and interaction perceptible
before source counts or build details. Use ordinary documentation prose after the
introduction. Place the brief reconstruction notice and the introduction's editorial-basis
and birth-date source links together in the later **Scope and current status** section
(or its translated equivalent), without interrupting the introduction or its transition
to orientation/navigation.

Follow the guide's [default content order](readme-experience.md#default-content-order):
title/introduction; one-sentence orientation and navigation;
distinct concrete uses; getting started; repository/loading relationships; sources and
their contributions; scope/current status including the reconstruction notice and its
supporting links; license. Headings and narrative rhythm remain flexible; navigation,
uses and setup remain delivery responsibilities.
Explicit user instructions and destination documentation requirements take precedence,
while the complete opening, usable entry and important limitations stay visible.

Use situations, individual questions or tasks without accompanying answers; conversation
excerpts, simulated exchanges and sample persona responses are not delivery components.
Start setup with the shortest actual installation/invocation steps and the default language
and explicit override. Keep detailed configuration secondary. Usage instructions, including
plain-system-prompt setup, must include the full core and both indexes, with
depth files added when relevant. Map actual files and loading responsibilities,
keeping maintenance records outside ordinary runtime. Explain sources by contribution
while retaining attribution, periods and disagreements. Choose tables or diagrams for
their informational purpose, not a diagram quota or a compulsory reasoning pipeline.

Describe what the edition supports, its actual completion status and the
practical limits affecting each promise. Preserve the scope of older work.
An ordinary edition can be complete with no behavioral evidence. It cannot
claim measured likeness. A README-only edit preserves the edition's status.
Keep historical study details outside the introduction.

## Maintainer records

For personas the former `fidelity-ledger/` is now `transworld-identity/`.
Keep one live directory outside ordinary runtime. For a new or explicitly
migrated v2 edition the complete default set is four files.

| File | What belongs here |
| --- | --- |
| `scope.md` | The historical person, represented years, roles and domains, source boundaries, editions and omissions. State where translation, editing, disputed authorship or transcription limits wording and where new applications begin. |
| `provenance.md` | Source inventory, actual reading and OCR boundaries, inherited vs newly checked material, revision, editorial choices, allocation, notable changes and unresolved limits. Link any useful existing reading log. |
| `question-map.json` | The [per-work record](question-map.md#record-the-work-behind-each-passage) with actual reading, locators, attribution, distinct contributions, single heading targets and reasons for omissions. Include inspected works yielding nothing. Preserve v1 for ordinary v1 additions. Unmapped legacy editions retain their private additions record. |
| `validation.json` | The [offline completion record](standard-workflow.md#finish-offline), generated once at delivery. It contains file checks, the editor's brief statement and dependencies, limitations, the basis for readiness and an honest `not_run` for recognition. It makes no behavioral finding. |

Keep substantive evidence in the actual prose and work map. No parallel per-claim
form, separate review file, evidence packet, chapter summary or file-per-book
requirement. Existing `reading.md`, `episodic.md`, allocation notes, source indexes
or `evidence.json` can carry unique work. Retain useful content and effective
dependencies. Consolidate redundant accounts only after preserving that work.

**Conditional only.** Create `history/` or `migrations/` only when preserving
previous bytes or recording a real migration. Never create empty placeholders.
Preserve distinct frozen runs and earlier reports. Separate commissioned research
may use `recognition-profile.md`, plans, `runs/`, `fidelity.json`, scores or detailed
evidence packets. None belongs on the ordinary production checklist. Keep raw
sources, extracted full text, private paths, workflow databases, prompt scratch
and credentials out of the deliverable. See [upgrade cleanup](migration.md#clear-superseded-material).

The host may link records for maintenance or explicit source inspection only.
Keep ordinary conversation independent of them, including through `AGENTS.md`,
`CLAUDE.md` and indirect links. State the consequences of actual material limits
at the point of use. Missing sources do not make a person habitually hesitant.
