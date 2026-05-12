# Local-first Protocol

Use this protocol when the user provides files, transcripts, notes, chat exports, emails, meeting records, internal memos, or private documents.

## Priority order

1. User-provided local corpus.
2. User-provided metadata or instructions.
3. Public primary sources, only if needed.
4. Public secondary sources, only for context.

## Privacy behavior

- Do not expose long private excerpts in the generated Skill.
- Use paraphrases for sensitive private material.
- Mark private evidence as `primary_local` in `sources.jsonl`.
- If the generated Skill may be shared, include a warning in `skill-card.md`.
- Ask before including verbatim private quotes.

## Local corpus intake

Create `references/research/09-local-corpus.md` with:

```markdown
# Local Corpus Notes

## Files reviewed

| file | type | coverage | sensitivity | notes |
|---|---|---|---|---|

## Strong patterns

## Weak or missing coverage

## Private-source boundaries

## Public research needed
```

## Source IDs

Local source IDs should use `L` prefix when helpful:

```json
{"source_id":"L001","source_type":"primary_local","quality_score":1.0,"title":"founder interview transcript"}
```

## When to search publicly

Use public research only when:

- the user asks for public context
- local materials reference public events requiring verification
- you need a contrast or benchmark
- local evidence is too thin for the requested target

## Generated Skill boundaries

Local-first Skills must say:

- what local materials they are based on
- what they do not know
- whether public context was used
- whether private evidence was paraphrased
