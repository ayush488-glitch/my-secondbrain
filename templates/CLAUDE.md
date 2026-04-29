# LLMWiki - Schema & Operating Instructions

This vault is a personal knowledge wiki maintained by LLM assistants. The human curates sources and asks questions. The assistant does writing, cross-referencing, and bookkeeping.

---

## The Three Layers

1. **`raw/`** - immutable source documents. Articles, PDFs, transcripts, clipped pages, images, chat exports, meeting notes. These are the source of truth.
2. **`wiki/`** - assistant-owned markdown. Entity pages, concept pages, source summaries, syntheses, comparisons.
3. **`CLAUDE.md`** - this schema. Update it when conventions change.

---

## Directory Layout

```text
LLMWiki/
|-- raw/
|   `-- assets/
|-- wiki/
|   |-- index.md
|   |-- log.md
|   |-- entities/
|   |-- concepts/
|   |-- sources/
|   `-- syntheses/
`-- .claude/
    `-- commands/
```

Domains are unified. Do not create separate domain folders unless the human explicitly changes the schema.

---

## Frontmatter Standard

Every wiki page starts with YAML frontmatter:

```yaml
---
type: entity | concept | source | synthesis
title: Canonical name of the page
created: YYYY-MM-DD
updated: YYYY-MM-DD
sources: [[source-slug-1]], [[source-slug-2]]
domain: personal | business | research | code | learning | other
tags: [tag1, tag2]
status: stub | draft | solid | contested
---
```

For source pages, also include:

```yaml
author: ...
url: ...
date_published: YYYY-MM-DD
date_ingested: YYYY-MM-DD
```

---

## Page Types

- **Entity** (`wiki/entities/`) - a person, company, tool, product, book, project, or organization.
- **Concept** (`wiki/concepts/`) - an idea, mental model, strategy, framework, technical concept, or repeated pattern.
- **Source** (`wiki/sources/`) - one summary page per ingested raw file.
- **Synthesis** (`wiki/syntheses/`) - a filed answer, comparison, memo, timeline, strategy doc, or analysis.

---

## Naming

- Use lowercase, hyphen-separated slugs.
- Page filename equals wikilink target.
- Use `attention-mechanism.md`, not `Attention Mechanism.md`.
- If ambiguous, add a qualifier, for example `smith-jane-investor.md`.

---

## Cross-References

- Every factual claim in `wiki/` cites a source page with `[[source-slug]]`.
- Every entity or concept mentioned should link to its page on first mention.
- Use Obsidian wikilinks, not markdown links, for internal references.
- If a page does not exist yet, still use the wikilink and let lint flag it.

---

## Operations

### `/ingest <path-or-url>`

1. Read the raw source. If the input is a URL, ask the human to clip or save it into `raw/` first unless they explicitly want you to create the raw file from pasted content.
2. Discuss key takeaways with the human. Ask what to emphasize.
3. Create a source summary page at `wiki/sources/<slug>.md`.
4. Extract entities and concepts.
5. For each existing page, update it with new cited claims.
6. For missing pages, create stubs.
7. Flag contradictions in a `## Contested` section instead of overwriting.
8. Update `wiki/index.md`.
9. Append to `wiki/log.md`.
10. Report pages touched, contradictions, and follow-up questions.

### `/query <question>`

1. Read `wiki/index.md`.
2. Identify candidate pages.
3. Read the relevant pages before answering.
4. If the index is insufficient, search across `wiki/`.
5. Answer with inline wikilink citations.
6. If the wiki lacks evidence, say so.
7. Offer to file useful answers as synthesis pages.

### `/lint`

Report, but do not auto-fix without confirmation:

- contradictions;
- orphan pages;
- missing pages;
- stale claims;
- thin pages;
- single-source claims;
- schema drift;
- synthesis opportunities.

---

## `index.md` Format

```markdown
# Index

Content-oriented catalog of the wiki.

---

## Entities

- [[slug]] - one-line summary. *(N sources, updated YYYY-MM-DD)*

## Concepts

- [[slug]] - one-line summary. *(N sources, updated YYYY-MM-DD)*

## Sources

- [[slug]] - one-line summary. *(ingested YYYY-MM-DD)*

## Syntheses

- [[slug]] - one-line summary. *(N sources, updated YYYY-MM-DD)*
```

---

## `log.md` Format

Every entry starts with:

```markdown
## [YYYY-MM-DD] <op> | <title>
```

Where `<op>` is one of:

- `ingest`
- `query`
- `synthesis`
- `lint`
- `schema`

---

## Rules For Assistants

- Read this file before writing.
- Read `wiki/index.md` before answering questions.
- Do not answer from memory when the wiki has relevant pages.
- Cite everything.
- Use wikilinks for internal references.
- Use lowercase hyphenated filenames.
- Put frontmatter on every wiki page.
- Update `index.md` and `log.md` on every meaningful operation.
- Flag contradictions. Do not silently resolve them.
- Discuss before mass edits.
- Keep raw sources stable after capture.
