# /ingest — Ingest A Raw Source Into The Wiki

**Argument:** `$ARGUMENTS` — a path to a file in `raw/`, or pasted source material.

Read `CLAUDE.md` first if you have not already this session. Follow its schema exactly.

## Steps

1. **Load the source.**
   - If `$ARGUMENTS` is a path under `raw/`, read it.
   - If it is a URL, ask the user to clip it into `raw/` using Obsidian Web Clipper, unless they explicitly ask you to save the pasted content yourself.
   - If it is pasted material, ask `Ingest this?` before writing it into `raw/`.

2. **Discuss before writing.**
   - Give the user a 5-8 bullet summary of key takeaways.
   - Ask what to emphasize.
   - Ask whether any existing wiki pages obviously connect.
   - Wait for input before writing.

3. **Plan the write.**
   - Source summary page to create.
   - Entity pages to create or update.
   - Concept pages to create or update.
   - Contradictions with existing claims, if any.
   - Confirm before executing if the write touches more than 15 pages.

4. **Execute the write.**
   - Create `wiki/sources/<slug>.md` with full frontmatter.
   - Update existing entity/concept pages with new cited claims.
   - Create missing pages as stubs.
   - Add or extend `## Contested` sections for contradictions.
   - Use wikilinks for internal references.

5. **Update `wiki/index.md`.**
   - Add new pages under the correct category.
   - Update one-liners and source counts for substantially revised pages.

6. **Append to `wiki/log.md`.**

```markdown
## [YYYY-MM-DD] ingest | <source title>

- Source: [[<source-slug>]]
- Pages created: [[...]]
- Pages updated: [[...]]
- Contradictions flagged: ...
- Follow-ups: ...
```

7. **Report back.**
   - Pages touched.
   - Contradictions surfaced.
   - Suggested follow-up questions.

## Rules

- Lowercase hyphenated slugs.
- Every claim in a wiki page cites `[[source-slug]]`.
- Do not silently overwrite contradictions.
- Keep raw sources stable after capture.

