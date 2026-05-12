# Evidence Ledger Specification

The evidence ledger is the audit trail for a generated Skill. Store it in `references/research/` inside the generated target Skill.

## Files

```text
references/research/sources.jsonl
references/research/quotes.jsonl
references/research/claim-ledger.jsonl
references/research/scored-claims.jsonl
references/research/model-map.md
```

## `sources.jsonl`

One source per line.

Required fields:

```json
{
  "source_id": "S001",
  "title": "source title",
  "author": "author or speaker",
  "year": 2024,
  "url": "optional url",
  "source_type": "primary_video",
  "quality_score": 0.95,
  "accessed_at": "2026-04-27",
  "notes": "why this source matters"
}
```

Recommended `source_type` values:

- `primary_book`
- `primary_essay`
- `primary_video`
- `primary_interview`
- `primary_social`
- `primary_local`
- `official_material`
- `authorized_biography`
- `peer_commentary`
- `high_quality_profile`
- `secondary_analysis`
- `summary`
- `unverified`

## `quotes.jsonl`

One quote, paraphrase, or evidence excerpt per line.

```json
{
  "quote_id": "Q001",
  "source_id": "S001",
  "locator": "chapter 3, 00:12:44, page 48, or section title",
  "text": "short quote or paraphrase",
  "evidence_type": "direct_quote",
  "tags": ["focus", "product", "decision"],
  "notes": "how this supports or complicates a claim"
}
```

Keep direct quotes short. Use paraphrase when length would be excessive.

## `claim-ledger.jsonl`

One candidate claim per line.

```json
{
  "claim_id": "C001",
  "claim": "The target prefers removing options over optimizing many options in parallel.",
  "claim_type": "mental_model_candidate",
  "source_ids": ["S001", "S003"],
  "quote_ids": ["Q001", "Q004"],
  "contradicting_quote_ids": ["Q009"],
  "domains": ["product", "management", "strategy"],
  "cross_domain": 0.9,
  "generativity": 0.8,
  "distinctiveness": 0.75,
  "boundary_clarity": 0.7,
  "counter_model_clarity": 0.8,
  "confidence": 0.78,
  "notes": "Strong for product decisions, weaker for exploratory research."
}
```

## Required claim fields

At minimum:

- `claim_id`
- `claim`
- `source_ids`
- `domains`
- `claim_type`

The scoring script can infer some values, but explicit values are better.

## Claim-to-model map

`model-map.md` should explain which claim IDs became models or heuristics.

Use this structure:

```markdown
# Model Map

## Core mental models

### Model 1: [name]
- claim ids: C001, C004
- source ids: S001, S003
- confidence: 0.82
- counter-model: [brief]

## Decision heuristics
...

## Discarded or downgraded claims
...
```

## Ledger rules

- No major model without claim IDs.
- No high-confidence model without at least one strong source.
- No core model without counter-evidence or a failure boundary.
- No source without a quality score.
- No private source excerpt should be exposed unless the user allows it.
