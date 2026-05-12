#!/usr/bin/env python3
import argparse
import json
from collections import defaultdict
from datetime import date
from pathlib import Path

def load_jsonl(path: Path):
    rows = []
    if not path.exists():
        return rows
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows

def source_group(source_type):
    if source_type.startswith("primary") or source_type == "official_material":
        return "primary/local"
    if source_type in {"summary", "unverified"}:
        return "weak/unverified"
    return "secondary"

def avg(values):
    return sum(values) / len(values) if values else 0.0

def main():
    parser = argparse.ArgumentParser(description="Generate skill-card.md for a target Skill.")
    parser.add_argument("target_dir")
    parser.add_argument("--out", default="")
    args = parser.parse_args()

    target_dir = Path(args.target_dir)
    research = target_dir / "references" / "research"
    sources = load_jsonl(research / "sources.jsonl")
    claims = load_jsonl(research / "scored-claims.jsonl") or load_jsonl(research / "claim-ledger.jsonl")

    by_group = defaultdict(list)
    for s in sources:
        by_group[source_group(s.get("source_type", "unverified"))].append(float(s.get("quality_score", 0.0)))

    core = [c for c in claims if c.get("classification") == "core_mental_model"]
    heuristics = [c for c in claims if c.get("classification") == "decision_heuristic"]

    title = target_dir.name
    skill_text = (target_dir / "SKILL.md").read_text(encoding="utf-8") if (target_dir / "SKILL.md").exists() else ""
    first_heading = next((line[2:].strip() for line in skill_text.splitlines() if line.startswith("# ")), title)

    lines = [
        f"# Skill Card: {first_heading}",
        "",
        "## Purpose",
        "",
        "Evidence-derived generated Skill for analysis, decisions, critique, explanation, or creation.",
        "",
        "## Recommended use",
        "",
        "- Use for model-based thinking, structured critique, and bounded perspective-taking.",
        "- Use with fresh research when the question depends on current facts.",
        "",
        "## Not recommended for",
        "",
        "- Claiming to represent the real person, team, or authority.",
        "- High-stakes advice without independent verification.",
        "- Unsupported private knowledge or certainty.",
        "",
        "## Source coverage",
        "",
        "| source class | count | average quality |",
        "|---|---:|---:|",
    ]
    for group in ["primary/local", "secondary", "weak/unverified"]:
        scores = by_group.get(group, [])
        lines.append(f"| {group} | {len(scores)} | {avg(scores):.2f} |")

    lines.extend([
        "",
        "## Core model confidence",
        "",
        "| claim id | claim | confidence | score | counter-model present |",
        "|---|---|---:|---:|---|",
    ])
    for c in core:
        counter = bool(c.get("contradicting_quote_ids") or c.get("counter_evidence") or c.get("failure_mode"))
        lines.append(f"| {c.get('claim_id', '')} | {c.get('claim', '')[:90]} | {float(c.get('confidence', 0.0)):.2f} | {float(c.get('model_score', 0.0)):.2f} | {counter} |")

    lines.extend([
        "",
        "## Summary counts",
        "",
        f"- core mental models: {len(core)}",
        f"- decision heuristics: {len(heuristics)}",
        f"- total claims: {len(claims)}",
        f"- total sources: {len(sources)}",
        "",
        "## Known weaknesses",
        "",
    ])
    if not sources:
        lines.append("- No sources have been registered yet.")
    if not core:
        lines.append("- No scored core mental models yet.")
    weak_count = len(by_group.get("weak/unverified", []))
    if weak_count:
        lines.append(f"- Contains {weak_count} weak or unverified sources; do not let them drive core models.")
    if sources and core and not weak_count:
        lines.append("- Review manually for subtle overfitting and missing counter-evidence.")

    lines.extend([
        "",
        "## Benchmark status",
        "",
        "- benchmark file: `references/benchmark/questions.json`",
        "- latest results: `references/benchmark/results.md`",
        "",
        "## Last updated",
        "",
        date.today().isoformat(),
    ])

    out = Path(args.out) if args.out else target_dir / "skill-card.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out)

if __name__ == "__main__":
    main()
