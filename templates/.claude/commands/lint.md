# /lint — Health Check The Wiki

Read `CLAUDE.md` first if you have not already this session.

Report findings. Do not auto-fix without user confirmation.

## Checks

1. **Contradictions**
   - Search for `## Contested`.
   - List unresolved contradictions.

2. **Orphans**
   - Find pages with no inbound wikilinks.
   - Decide whether they are legitimate leaf pages or abandoned pages.

3. **Missing pages**
   - Find wikilinks pointing to files that do not exist.

4. **Stale claims**
   - Flag fast-moving topics whose sources are old.

5. **Thin pages**
   - Find `status: stub` pages that now have enough material to promote.

6. **Data gaps**
   - Find important claims supported by only one source.

7. **Schema drift**
   - Find pages missing required frontmatter.

8. **Suggested syntheses**
   - Suggest 3-5 synthesis pages worth filing.

## Output

Group findings by check. For each finding, include the slug and a one-line diagnosis.

End by asking:

- Want me to address any of these now?
- Promote any stub to draft?
- File any suggested synthesis?

## Log Entry

```markdown
## [YYYY-MM-DD] lint | <brief summary>

- Contradictions: N
- Orphans: N
- Missing pages: N
- Stale: N
- Thin stubs: N
- Suggested follow-ups: ...
```

