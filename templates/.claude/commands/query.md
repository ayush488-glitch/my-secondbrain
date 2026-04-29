# /query — Answer A Question From The Wiki

**Argument:** `$ARGUMENTS` — the user's question.

Read `CLAUDE.md` first if you have not already this session.

## Steps

1. Read `wiki/index.md`.
2. Identify candidate pages.
3. Read the candidate pages.
4. If the index is insufficient, search across `wiki/` for relevant terms.
5. If the wiki does not have enough evidence, say so clearly.
6. Answer with inline wikilink citations, for example `[[page-name]]`.
7. Offer to file useful answers as synthesis pages.
8. Append a short `query` or `synthesis` entry to `wiki/log.md`.

## Good Answer Shapes

- Direct prose for simple questions.
- Comparison table for comparison questions.
- Timeline for chronological questions.
- Bulleted list for enumerative questions.
- Memo format for strategic questions.

## Log Entry For Filed Synthesis

```markdown
## [YYYY-MM-DD] synthesis | <question-as-title>

- Filed: [[<synthesis-slug>]]
- Pages consulted: [[...]]
- Gaps surfaced: ...
```

## Log Entry For Unfiled Query

```markdown
## [YYYY-MM-DD] query | <question>

- Pages consulted: [[...]]
- Outcome: answered without filing | insufficient data | flagged gaps
```

