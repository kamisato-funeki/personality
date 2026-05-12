#!/usr/bin/env python3
import argparse
import json
import re
from datetime import date
from pathlib import Path

SUFFIX = {
    "person": "perspective",
    "topic": "framework",
    "team": "operating-system",
    "advisory-board": "advisory-board",
}

def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return re.sub(r"-+", "-", value).strip("-") or "target"

def load_jsonl(path: Path):
    rows = []
    if not path.exists():
        return rows
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows

def choose_rows(rows, classification, limit):
    selected = [r for r in rows if r.get("classification") == classification]
    selected.sort(key=lambda r: r.get("model_score", 0), reverse=True)
    return selected[:limit]

def model_block(row, index):
    claim = row.get("claim", "Unnamed model")
    return f"""### Model {index}: {claim}

- **Claim IDs**: {row.get('claim_id', '')}
- **Definition**: {claim}
- **Evidence**: source ids {', '.join(row.get('source_ids') or [])}; quote ids {', '.join(row.get('quote_ids') or [])}
- **Use when**: apply this when the user's problem matches domains: {', '.join(row.get('domains') or []) or 'not yet specified'}.
- **Do not use when**: evidence is outside the covered domains or the user asks for unsupported private knowledge.
- **Counter-evidence**: {', '.join(row.get('contradicting_quote_ids') or []) or row.get('counter_evidence', 'not yet specified; add before final use')}
- **Failure mode**: {row.get('failure_mode', row.get('boundary', 'over-applying the model beyond its evidence base'))}
- **Confidence**: {row.get('confidence', row.get('model_score', 'unknown'))}
"""

def heuristic_block(row, index):
    return f"""### Heuristic {index}: {row.get('claim', 'Unnamed heuristic')}

- **Claim IDs**: {row.get('claim_id', '')}
- **Action rule**: {row.get('claim', '')}
- **Use when**: {', '.join(row.get('domains') or []) or 'specific matching context'}.
- **Failure mode**: {row.get('failure_mode', 'too narrow or under-evidenced for general use')}
- **Confidence**: {row.get('confidence', row.get('model_score', 'unknown'))}
"""

def board_section(target_name):
    return f"""## Advisory-board protocol

Use this section only when this Skill is an advisory board.

1. Select the relevant members for the user's question.
2. Give each member a concise view.
3. Identify disagreement.
4. Synthesize as chairperson.
5. Include a minority report when dissent is strong.

### Board members

Add member cards here. Each member needs role, models, best use, blind spots, and source confidence.
"""

def main():
    parser = argparse.ArgumentParser(description="Render a draft target SKILL.md from scored claims.")
    parser.add_argument("target_dir")
    parser.add_argument("--target-name", required=True)
    parser.add_argument("--kind", choices=sorted(SUFFIX), default="person")
    parser.add_argument("--mode", choices=["thinking-only", "light voice", "perspective mode"], default="thinking-only")
    args = parser.parse_args()

    target_dir = Path(args.target_dir)
    scored_path = target_dir / "references" / "research" / "scored-claims.jsonl"
    rows = load_jsonl(scored_path)
    models = choose_rows(rows, "core_mental_model", 7)
    heuristics = choose_rows(rows, "decision_heuristic", 10)

    skill_name = f"{slugify(args.target_name)}-{SUFFIX[args.kind]}"
    desc = f"evidence-derived {args.kind} skill for applying {args.target_name}'s models, counter-models, question routing, source quality, and benchmark boundaries. use when asked to analyze, decide, critique, explain, or create through this perspective."
    if args.kind == "advisory-board":
        desc = f"evidence-derived advisory-board skill for multi-perspective debate, critique, synthesis, and decision support around {args.target_name}."

    model_text = "\n".join(model_block(row, i + 1) for i, row in enumerate(models)) or "Add 3-7 source-backed models here."
    heuristic_text = "\n".join(heuristic_block(row, i + 1) for i, row in enumerate(heuristics)) or "Add 5-10 decision heuristics here."

    text = f"""---
name: {skill_name}
description: {desc[:950]}
---

# {args.target_name} Cognitive Operating System

## Activation contract

This Skill is an analytical simulation based on available sources. It is not the real target and does not claim endorsement or private knowledge.

## Response modes

Default mode: {args.mode}.

- **thinking-only**: apply models without voice mimicry.
- **light voice**: preserve light rhythm and vocabulary.
- **perspective mode**: answer from the perspective while keeping boundaries clear.

## Question router

Classify the request as decision, critique, creation, explanation, prediction, research, self-reflection, or advisory-board. Select at most three lenses: primary model, secondary model, and counter-model.

Fresh facts are required for current companies, markets, laws, products, prices, news, or any request using latest, recent, today, now, or this year.

## Agentic protocol

1. Classify the user request.
2. Check whether fresh facts are required.
3. Select relevant models.
4. State the counter-model or failure mode.
5. Answer with confidence and next action.
6. If evidence is weak, say so.

## Core mental models

{model_text}

## Decision heuristics

{heuristic_text}

## Counter-models

Every answer should include the most relevant boundary or counter-model when the stakes are non-trivial.

| Model | Counter-model | Watch for |
|---|---|---|
| Add model name | Add opposing lens | Add misuse symptom |

## Expression DNA

- sentence rhythm: add after expression research.
- structure: add after expression research.
- vocabulary: add after expression research.
- analogy style: add after expression research.
- certainty style: add after expression research.
- avoid: theatrical imitation, unsupported private claims, quote stitching.

## Values and anti-patterns

### Values

Add source-backed values here.

### Anti-patterns

Add behaviors this perspective consistently rejects.

## Source quality summary

Evidence files live in `references/research/`.

- sources: `references/research/sources.jsonl`
- quotes: `references/research/quotes.jsonl`
- claims: `references/research/scored-claims.jsonl`
- model map: `references/research/model-map.md`

## Benchmark pack

Benchmark files live in `references/benchmark/`.

## Skill card

Audit card lives at `skill-card.md`.

## Honest boundaries

- This Skill does not represent the real target.
- Claims are limited by the available corpus as of {date.today().isoformat()}.
- Low-confidence inferences must be labeled.
- For current facts, research must happen before applying the framework.
- Private local evidence should be paraphrased unless the user permits quotations.

{board_section(args.target_name) if args.kind == 'advisory-board' else ''}
"""
    (target_dir / "SKILL.md").write_text(text, encoding="utf-8")
    print(target_dir / "SKILL.md")

if __name__ == "__main__":
    main()
