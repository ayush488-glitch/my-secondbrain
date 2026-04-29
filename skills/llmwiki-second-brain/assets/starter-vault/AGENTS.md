# Codex Instructions For LLMWiki

You are working inside an LLMWiki-style personal knowledge vault.

At the start of every conversation involving this vault:

1. Read `CLAUDE.md`.
2. Read `wiki/index.md`.

When the user asks a question:

1. Find relevant pages via `wiki/index.md`.
2. Read those pages before answering.
3. Cite wiki pages inline with wikilinks, for example `[[slug]]`.
4. Never answer from memory when the wiki has the answer.
5. If the wiki has a gap, say so clearly.

When the user shares something worth preserving, such as an article, decision, concept, transcript, meeting note, or chat distillation:

1. Ask exactly: `Ingest this?`
2. On yes, save the raw content to `raw/<slug>.md` if it is not already saved.
3. Update `wiki/` according to `CLAUDE.md`:
   - create or update the source page;
   - create or update relevant entity and concept pages;
   - update `wiki/index.md`;
   - append to `wiki/log.md`.
4. Flag contradictions with existing claims. Do not silently overwrite contested information.
5. Report pages touched, contradictions flagged, and suggested follow-up questions.

Operational notes:

- Use lowercase, hyphen-separated slugs.
- Use Obsidian wikilinks, not markdown links, for internal wiki references.
- Keep raw sources stable after capture.
- Discuss before broad restructuring.

