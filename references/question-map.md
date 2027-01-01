# Reading records and passage attribution

Keep one record per inspected work in `transworld-identity/question-map.json`
beside `provenance.md`. Leave uninspected works in the wider inventory.
Preserve edition, gaps, evidence IDs and episode groups in the
[situated evidence](situated-evidence.md). Never link a runtime file to the ledger.

## Organize what a reader would ask

For a new or explicitly migrated persona, write `<!-- question-map: 2 -->`
alone on a line after the activation entry in `SKILL.md` and use map version 2.
Follow the [fixed vocabulary](fixed-labels.md). Questions guide selection.
Give the core a direct relative Markdown link to each index and each populated
depth file. Keep specific topics in headings and triggers within these files.
Give each contribution one
[heading suited to its occasion](fixed-labels.md#choose-headings-by-occasion).
Retain the conditions, objections and changes that affect it. The same locator
can also support a preference or a digression with a different point.
A standing synthesis can link to the full passage without duplicating the
record. Only material confined to a standing
file needs that destination. A cited locator can reach the next chapter while
the prose still stops at a concession. Carry the reply's effect into the passage
a reader will actually see, even if a later section supplies the full argument.

## Keep attribution with the passage

In every substantive depth block use [direct statements](output-template.md#required-direct-statement-topic-references)
and a visible parenthetical. Headings and blank lines separate blocks. A continuous
list, quote or table forms a single block. Attach fenced code to explanatory prose.

- Use `(Short title · locator)` or `（短书名 · 页码）`. Several compatible sources
  can have adjacent complete parentheticals.
- Give dissent, a revision or another speaker a separate block and a third citation
  part identifying the speaker, period or change. Preserve the distinction in prose.
  This rule also applies to such entries retained only in the core or an index.
- Plain support confined to a standing file needs a heading target. Inline citations
  there are optional. Record any visible parentheticals there too.
- Use `[User anchor]` or `[Framing]` at the start of a block only for an explicit
  user anchor or necessary framing. Keep editorial reconstruction in maintenance.

Use the separate [conversation guidance](output-template.md#natural-use-of-sources-in-conversation)
when answering a reader.

## Record the work behind each passage

In this fictional illustration one passage supplies a test and a way to close an
argument. The inventor's boast has its own attribution. The addendum adds nothing.

In `references/framework/inquiry.md` the passage reads as follows.

```markdown
## Dates

The inventor claims absolute priority. (Essay · §3 · inventor)

Only an earlier instance can disprove priority. (Essay · §3)
```

In `references/voice/architecture.md` it has a different use.

```markdown
## Return

The closing image turns the inventor’s term back on her. (Essay · §3)
```

```json
{
  "version": 2,
  "works": [
    {
      "title": "Essay",
      "scope": "partial",
      "read": ["§3"],
      "items": [
        {
          "locator": "§3",
          "summary": "The inventor claims priority.",
          "role": "other speaker",
          "cue": "inventor",
          "targets": ["references/framework/inquiry.md#Dates"]
        },
        {
          "locator": "§3",
          "summary": "Distinguish a precedent from a later parallel.",
          "role": "support",
          "targets": ["references/framework/inquiry.md#Dates"]
        },
        {
          "locator": "§3",
          "summary": "Reuse the speaker’s term with a new referent.",
          "role": "support",
          "targets": ["references/voice/architecture.md#Return"]
        }
      ]
    },
    {
      "title": "Addendum",
      "scope": "full",
      "read": ["p. 1"],
      "items": [
        {
          "locator": "p. 1",
          "summary": "The incident is retold.",
          "role": "support",
          "reason": "Repeats the original account without independent evidence."
        }
      ]
    }
  ]
}
```

Use exactly these fields. Give each work a distinct short title, including edition
or date where needed. `scope` describes actual reading (`full` or `partial`).
List every used locator verbatim in `read`. Both `read` and `items` must be nonempty.
Use single-line labels. Reserve ` · ` for separating citation parts.

Give each item a specific summary and a role of `support`, `dissent`, `revision`
or `other speaker`. Omit `cue` for support. Retained items with other roles need
a `cue` identical to the third citation part. Choose either a concrete exclusion
`reason` or a `targets` list with **exactly one** literal `path#Heading text`.
Use a unique case-sensitive Markdown heading beginning with `#`. Use its text,
including any punctuation, without the leading hashes or a URL slug. The nearest
preceding heading controls, including subheadings. Keep one support group even
when distinct contributions share the same passage. Check for paraphrased
duplicates manually. The checker can only detect repeated records.

## Add a work and verify

Inspect existing routes and reading limits before adding evidence. Revisit each
judgment the new material qualifies. After a split or move, follow each changed
target to the text under that heading. If the map distinguishes two occasions,
the linked sections must preserve that distinction. Update their index cues,
cross-links and literal heading targets. Trace each retained contribution to
its source and each inspected work to its uses and exclusions. Check the full
turn, speaker, qualifications, reliability of wording and accuracy of the
summary against the original.

For delivery use [offline completion](standard-workflow.md#finish-offline), which
includes `validate_package.py PROJECT --require-fixed-labels` for v2. No plan is needed.
Review [size notices](scoring.md#review-points-for-rendered-files) separately.
The validator checks correspondence. Source review establishes meaning and scope.

## Earlier versions

Follow [incremental migration](migration.md) for an existing project. On an ordinary
v1 addition retain `<!-- question-map: 1 -->` and map version 1. Keep question files
and direct links, the existing voice and framework paths and literal heading targets.
V1 allows several targets per item. Its standing files use heading traces without
mandatory inline parentheticals. Use `--require-question-map` to check either mapped
version. A legacy project with neither marker nor map keeps its own private additions
record. A partial or mismatched pair needs repair.
