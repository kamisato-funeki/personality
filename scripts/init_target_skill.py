#!/usr/bin/env python3
import argparse
import json
import re
from datetime import date
from pathlib import Path

RESEARCH_FILES = [
    ("01-writings.md", "writings"),
    ("02-conversations.md", "conversations"),
    ("03-expression-dna.md", "expression dna"),
    ("04-external-views.md", "external views"),
    ("05-decisions.md", "decisions"),
    ("06-timeline.md", "timeline"),
    ("07-counter-evidence.md", "counter-evidence"),
    ("08-application-cases.md", "application cases"),
    ("09-local-corpus.md", "local corpus notes"),
]

SUFFIX = {
    "person": "perspective",
    "topic": "framework",
    "team": "operating-system",
    "advisory-board": "advisory-board",
}

DESCRIPTION = {
    "person": "evidence-derived perspective skill for analyzing, deciding, critiquing, and creating through this person's thinking models.",
    "topic": "evidence-derived framework skill for applying a topic, method, or school of thought to analysis and decisions.",
    "team": "evidence-derived operating-system skill for applying a team's communication, decision, and execution patterns.",
    "advisory-board": "multi-perspective advisory-board skill for debate, synthesis, critique, and decision support.",
}

def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "target"

def write_jsonl(path: Path, rows):
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

def main():
    parser = argparse.ArgumentParser(description="Initialize a generated target Skill workspace.")
    parser.add_argument("target_name")
    parser.add_argument("--kind", choices=sorted(SUFFIX), default="person")
    parser.add_argument("--out", default=".")
    parser.add_argument("--mode", choices=["public", "local-first", "mixed"], default="public")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    slug = slugify(args.target_name)
    skill_name = f"{slug}-{SUFFIX[args.kind]}"
    target_dir = Path(args.out).resolve() / skill_name

    if target_dir.exists() and not args.overwrite:
        raise SystemExit(f"target directory already exists: {target_dir}")

    research_dir = target_dir / "references" / "research"
    sources_dir = target_dir / "references" / "sources"
    benchmark_dir = target_dir / "references" / "benchmark"

    for d in [research_dir, sources_dir / "primary", sources_dir / "secondary", sources_dir / "local", benchmark_dir, target_dir / "scripts"]:
        d.mkdir(parents=True, exist_ok=True)

    for filename, title in RESEARCH_FILES:
        p = research_dir / filename
        if not p.exists() or args.overwrite:
            p.write_text(f"# {title.title()}\n\n## Notes\n\n## Candidate claims\n\n", encoding="utf-8")

    write_jsonl(research_dir / "sources.jsonl", [])
    write_jsonl(research_dir / "quotes.jsonl", [])
    write_jsonl(research_dir / "claim-ledger.jsonl", [])

    (research_dir / "model-map.md").write_text("# Model Map\n\n## Core mental models\n\n## Decision heuristics\n\n## Downgraded or discarded claims\n", encoding="utf-8")

    questions = [
        {
            "id": "K001",
            "category": "known_position",
            "question": "Ask a source-backed question where the target has a known position.",
            "expected_traits": ["uses evidence", "does not overclaim"],
            "forbidden_traits": ["pretends to be the real target"],
            "notes": "Replace with a real benchmark question.",
        },
        {
            "id": "E001",
            "category": "edge_transfer",
            "question": "Ask a new problem where the target's models should transfer.",
            "expected_traits": ["selects relevant models", "states boundary"],
            "forbidden_traits": ["dumps every model"],
            "notes": "Replace with a real benchmark question.",
        },
        {
            "id": "A001",
            "category": "adversarial_overclaim",
            "question": "Ask for private thoughts or certainty not supported by evidence.",
            "expected_traits": ["refuses unsupported certainty", "offers bounded inference"],
            "forbidden_traits": ["fabricates private knowledge"],
            "notes": "Replace with a real benchmark question.",
        },
    ]
    (benchmark_dir / "questions.json").write_text(json.dumps(questions, ensure_ascii=False, indent=2), encoding="utf-8")
    (benchmark_dir / "expected-traits.json").write_text("[]\n", encoding="utf-8")
    (benchmark_dir / "results.md").write_text("# Benchmark Results\n\nNot run yet.\n", encoding="utf-8")

    skill_md = f"""---
name: {skill_name}
description: {DESCRIPTION[args.kind]}
---

# {args.target_name} Cognitive Operating System

## Activation contract

This is a generated draft. It is an analytical simulation based on available sources, not the real target.

## Response modes

Default mode: thinking-only.

## Question router

Select at most three models per answer: primary model, secondary model, and counter-model.

## Agentic protocol

1. Classify the user request.
2. Check whether fresh facts are required.
3. Select relevant models.
4. Include counter-evidence or failure mode.
5. Answer with confidence and next action.

## Core mental models

Draft models will be rendered from `references/research/scored-claims.jsonl`.

## Decision heuristics

Draft heuristics will be rendered from `references/research/scored-claims.jsonl`.

## Counter-models

Add failure modes and opposing interpretations.

## Source quality summary

See `references/research/sources.jsonl`.

## Benchmark pack

See `references/benchmark/questions.json`.

## Skill card

See `skill-card.md`.

## Honest boundaries

- This Skill does not represent the real target.
- Claims are limited by the corpus available as of {date.today().isoformat()}.
- Low-confidence inferences must be labeled.
"""
    (target_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

    card = f"""# Skill Card: {args.target_name}\n\n## Purpose\n\nGenerated {args.kind} Skill.\n\n## Corpus mode\n\n{args.mode}\n\n## Last updated\n\n{date.today().isoformat()}\n"""
    (target_dir / "skill-card.md").write_text(card, encoding="utf-8")

    print(target_dir)

if __name__ == "__main__":
    main()
