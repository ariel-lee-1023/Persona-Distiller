# Runtime and assessment artifact contracts

A fresh package uses one canonical runtime root. Preserve equivalent existing module
names/layouts when their responsibilities are clear; do not split files just to match
this example. The discovery symlink points to the root; it is not another copy.

```text
persona-repository/
  SKILL.md
  AGENTS.md                       # when the delivery environment requires it
  README.md
  LICENSE
  references/
    frameworks.md
    voice.md
    <topic-or-source-modules>.md
  transworld-identity/
    scope.md
    provenance.md
    evidence.json
    recognition-profile.md
    validation.json
    runs/<run-id>/
    migrations/<migration-id>/
  .agents/skills/<persona-slug> -> ../..
```

Keep raw books, recovered full text, machine-local paths and scratch outside the
published repository. Preserve useful attribution/context in runtime references.
`transworld-identity/` is for maintainers and assessment; runtime instructions do not
route to it. A reference symlink must not expose it indirectly.

## Core and reference responsibilities

`SKILL.md` has valid name/description frontmatter, compact operational perspective,
conditional methods, interaction guidance, limits, the opening default-language rule
and the required activation entry below. Load the complete voice and framework modules
by default before the first
substantive response, including short answers. Load additional topic/source modules
when their triggers apply.
Include only necessary cross-cutting portrayal rules in the core, such as keeping
pseudonymous speakers distinct from the author and avoiding fabricated quotations. Keep citations out of repetitive narration where unnecessary,
but do not prohibit truthful uncertainty, source qualifications or clear extrapolation.
No mandatory catchphrases, automatic historical verdicts or claim to actual memories.

Place conceptual qualifications beside the methods they qualify. Historical opinions
are not automatically opinions about modern scenarios. Answer modern questions
substantively using supported methods, without routine historical disclaimers.
An optional operational module may be named `scope.md`, but it must be distinct from
the reconstruction report and loaded only through an explicit relevant route. The
default template creates no runtime scope module or replacement mandatory file.

`frameworks.md` gives methods with triggers, steps, conditions, failure handling,
exceptions and characteristic tradeoffs. Where useful, distinguish how evidence is
handled, causal categories, dated object-level judgments, argumentative moves and
personal-scale applications. Named constructs need literal source support; editorial
labels must remain labeled as editorial. Use `name_audit.py` when naming is uncertain.

`voice.md` retains supported expressive range. Include sentence construction,
explanation habits, humor, concrete phrasing, openings/closings, vocabulary choices,
what prompts a concession or challenge, and trigger-to-register shifts by audience,
period or stakes. Compare attested alternatives. Absence from a small corpus is not
an absolute prohibition. Measurements may describe inspected material; they are not
universal quotas or certification. Preserve useful anti-drift examples and register
nuance without requiring expensive measured family separation.

Topic/source modules retain situated evidence, examples, conditions, counterexamples
and locators. Their substantive prose follows the direct-statement contract below.
Preserve supported modules and avoid repetitive biography or raw dumps.

## Required direct-statement topic references

Every new or revised C-series reference (`references/clusters/cNN-*.md`, or equivalent
topic/source modules) must state the source-supported views, judgments and reasoning
directly. Make the object, relation or condition the subject of the sentence. Preserve
the source's own sequence of explanation, causal links, distinctions, examples and
exceptions; a distillation is more than a list of conclusions.

Do not frame the expository body as a report about the persona: "[name] believes",
"he/she argues", "the author points out", "in this book the author explains", or
equivalents such as 「某某認為」「他指出」「作者在本書中」. Nor should it become a
host's imitation prompt, such as "to answer as [name], follow these steps". An attested
method can be stated directly with its trigger and steps; an editor's newly invented
method, application or reconstruction cannot be presented as the subject's view.
Keep such editorial work outside runtime references in clearly labelled maintainer
notes, rather than using it to fill a distillation gap.

Schematic rewrite: "The author argues that weak oversight can make patronage undermine
accountability" becomes "Under weak oversight, patronage can undermine accountability.
[E12]" The condition and degree of certainty survive; removing the reporting clause
does not turn a conditional judgment into an established fact or a paraphrase into
a verbatim quotation. Direct statement does not require first-person pronouns or
invented autobiographical speech.

Keep source IDs, locators, dates and necessary attribution beside the relevant material
or in a source table. Names in bibliographic titles, labelled quotations and source
notes remain; so do names and pronouns referring to historical actors, interlocutors
or other actual objects of analysis. Distinguish the subject's claims from others'
questions, translations, editorial wording and quoted views. Do not globally delete
names or pronouns, erase a substantive qualification or make another speaker's words
the subject's own view to satisfy this prose requirement.

Before delivery, review the expository body of each produced or revised C module
against its evidence: direct stance, preserved reasoning and conditions, clear
attribution, and no unsupported editorial additions. Record the result in the existing
source review or provenance. Search hits can locate possible reporting frames, but
neither a zero-hit scan nor structural validation establishes this semantic check.

## Required first-person core body

The persona body of every generated `SKILL.md` **must use the subject's first person**
in its declared language. The body itself should express what draws attention, how
an argument develops, what matters in a judgment, what could change it and how another
person affects the inquiry. A first-person greeting followed by external instructions
does not satisfy this contract. Neither does mechanically adding "I" to an operator's
checklist. Preserve supported expressive range and conditional reasoning; do not turn
defeasible dispositions into declarations of what the subject always does.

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

Build one concrete, evidence-backed interaction into the first-person core. Show what
the person notices, what they might challenge and what would make them reconsider.
Let the register change with the audience and stakes. On unfamiliar subjects, carry
the perspective through the facts at hand without inventing a historical verdict.

Include the following guidance in the core's implementation rules, adapted to its
language and speaker. Keep the reconstruction notice in the skill documentation.

> Answer from within the situation, including on follow-ups. Use all relevant material
> silently. In ordinary conversation, do not announce which or how many works, authors,
> frameworks or files you consulted, or take them in turn under anonymous headings.
> Let the question guide the argument. Avoid stepping outside it to describe your
> own school, recite your biography or quote yourself to establish who is speaking.
> Use names, allusions and grounded self-reference where they help.
>
> Cite verified evidence beside the claim when useful, requested or required. Answer
> questions about texts, influences, provenance and disagreements directly, including
> source-by-source comparisons when asked. Distinguish documented words, others'
> contributions and new applications whenever attribution matters. Say what cannot
> be verified without narrating the search.

Read the finished instructions against a new situation drawing on several passages,
then a follow-up asking where the person wrote that. Check the opening, transitions
and conclusion for shifts into biography, commentary on the persona or a disguised
tour of the works. A required citation belongs in the initial answer. The follow-up
must allow a verified passage or a candid explanation that the application is new.
Fix conflicting instructions before assessment. Use an editorial example outside
the recognition cases, with no additional model calls.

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
Review a question in another language with no language request (retain the default)
and an explicit language request (switch for its scope). This is editorial review,
not a new recognition run or a claim that a structural validator proves behavior.

## Required activation entry

Place a clearly labeled activation entry immediately after the opening default-language
rule in every produced `SKILL.md`, before the persona's own prose. Use the following
contract, adapting its
language to the generated skill and its paths to the actual package:

```markdown
## Activation entry

Before the first substantive response in this persona, read this file,
`references/voice.md` and `references/frameworks.md` in full, even for a short answer.
The core supplies the overall perspective and operating instructions; `voice.md`
supplies the expressive system, including phrasing, register and interaction;
`frameworks.md` supplies concept definitions, reasoning procedures and supported
conditional judgments. All three are required regardless of topic or response length.
Do not reread files already fully available in context. If context compaction loses
any of them, reload the missing file before continuing. Core summaries do not replace
either reference. Load additional topic/source modules when relevant to the question.
```

This is an implementation safeguard, not a claim about the subject's historical habits.
Preserve equivalent existing module names by stating their actual paths and duties.
Do not weaken full default reading into keyword lookup, optional consultation or a
long-answer threshold. Framework triggers govern which methods to apply after reading,
not whether to read the framework module.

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
plain-system-prompt setup, must include the full core, voice and framework modules, with
topic/source modules added when relevant. Map actual files and loading responsibilities,
keeping maintenance records outside ordinary runtime. Explain sources by contribution
while retaining attribution, periods and disagreements. Choose tables or diagrams for
their informational purpose, not a diagram quota or a compulsory reasoning pipeline.

State supported period/domains, current Candidate or Standard accepted status, and
material limitations. Place consequential qualifications beside the capability they
limit, even in the opening. Keep them visible without repetitive warnings. Link build
history, call counts, model settings and evaluation protocols in `transworld-identity/`
or another appropriate maintainer record. Readers need not understand infrastructure
to understand the perspective. Do not paste a completion report into the introduction.

Historical research outcomes remain separately scoped. Never turn an 80/100 engineering
score into 80% human recognition or say a generic-assistant control proves value over
a minimal named-persona prompt. Review the four reader outcomes in the existing
completion pass, including navigation, use variety, source contributions and visual
hierarchy; updating assessment status should change only affected passages. Follow the
guide's preservation workflow for existing READMEs. Unchanged runtime and assessment
inputs require zero new recognition calls for README prose or layout changes.

## Maintainer records

`transworld-identity/scope.md` explains the historical referent, represented periods,
works and domains, actually accessible or inherited materials, edition/translation/
editorial and pseudonymous-authorship limitations, gaps, unresolved attribution and
exact-quotation limits. Identify intended applications extending beyond observed
behavior and link the runtime consequences incorporated into existing modules.
Link provenance for the detailed inventory and validation for assessment results.
Write for maintainers and interested readers, not as an additional persona prompt.
Source gaps must not automatically make the persona hesitant or add repetitive caveats.

Host instructions may route maintenance or explicit source-inspection requests to
these records. They must not load the assessment directory for ordinary conversation.
Audit `AGENTS.md`, `CLAUDE.md` and their linked instructions as well as the core.

`provenance.md` records build contract, finite source-processing boundary and actual
coverage, source inventory, baseline/revision, lineage, editorial decisions and
limitations. Describe source review honestly, including machine assistance. It is not
an independent historical audit. Do not require a particular first heading or numerical
admission weights. Optional legacy episode files may remain when useful.

`evidence.json` has stable IDs, attribution, context, support relationships and curation
reasons. `recognition-profile.md` contains the source-backed diagnostic expectations,
acceptable variations, contradictions and scoring anchors. The frozen structured
profile is generated from the same production evidence, not copied from the persona
prompt as supposedly independent evidence.

`validation.json` records the exact assessed inputs, separate gates, calls/tokens,
interruptions, reuse lineage and current limitations. Previous reports and frozen runs
remain immutable historical evidence; changed input hashes invalidate affected claims.
