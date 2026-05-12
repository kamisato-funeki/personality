#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

WEIGHTS = {
    "cross_domain": 0.18,
    "generativity": 0.20,
    "distinctiveness": 0.17,
    "boundary_clarity": 0.14,
    "counter_model_clarity": 0.14,
    "source_quality": 0.12,
    "evidence_breadth": 0.05,
}

def load_jsonl(path: Path):
    if not path or not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows

def clamp(value):
    try:
        value = float(value)
    except Exception:
        return 0.0
    return max(0.0, min(1.0, value))

def avg_source_quality(source_ids, sources):
    scores = []
    for sid in source_ids or []:
        if sid in sources:
            scores.append(float(sources[sid].get("quality_score", 0.25)))
    if not scores:
        return 0.0
    return sum(scores) / len(scores)

def infer_cross_domain(claim):
    domains = claim.get("domains") or []
    return min(len(set(domains)) / 3.0, 1.0)

def infer_counter_model(claim):
    if claim.get("counter_model_clarity") is not None:
        return clamp(claim.get("counter_model_clarity"))
    if claim.get("contradicting_quote_ids") or claim.get("counter_evidence") or claim.get("failure_mode"):
        return 0.75
    return 0.15

def infer_boundary(claim):
    if claim.get("boundary_clarity") is not None:
        return clamp(claim.get("boundary_clarity"))
    if claim.get("failure_mode") or claim.get("do_not_use_when") or claim.get("boundary"):
        return 0.70
    return 0.20

def classify(score, source_quality, counter_model):
    if score >= 0.75 and source_quality >= 0.50 and counter_model >= 0.50:
        return "core_mental_model"
    if score >= 0.55:
        return "decision_heuristic"
    if score >= 0.35:
        return "background_view"
    return "discard"

def score_claim(claim, sources):
    source_ids = claim.get("source_ids") or []
    metrics = {
        "cross_domain": clamp(claim.get("cross_domain", infer_cross_domain(claim))),
        "generativity": clamp(claim.get("generativity", claim.get("confidence", 0.5))),
        "distinctiveness": clamp(claim.get("distinctiveness", 0.5)),
        "boundary_clarity": infer_boundary(claim),
        "counter_model_clarity": infer_counter_model(claim),
        "source_quality": clamp(claim.get("source_quality", avg_source_quality(source_ids, sources))),
        "evidence_breadth": min(len(set(source_ids)) / 3.0, 1.0),
    }
    score = sum(metrics[k] * WEIGHTS[k] for k in WEIGHTS)
    claim["score_metrics"] = {k: round(v, 3) for k, v in metrics.items()}
    claim["model_score"] = round(score, 3)
    claim["classification"] = classify(score, metrics["source_quality"], metrics["counter_model_clarity"])
    if "confidence" not in claim:
        claim["confidence"] = round((score + metrics["source_quality"]) / 2, 3)
    return claim

def write_model_map(rows, path: Path):
    groups = {"core_mental_model": [], "decision_heuristic": [], "background_view": [], "discard": []}
    for row in rows:
        groups.setdefault(row.get("classification", "discard"), []).append(row)
    lines = ["# Model Map", ""]
    for title, key in [
        ("Core mental models", "core_mental_model"),
        ("Decision heuristics", "decision_heuristic"),
        ("Background views", "background_view"),
        ("Discarded", "discard"),
    ]:
        lines.extend([f"## {title}", ""])
        for row in groups.get(key, []):
            lines.append(f"### {row.get('claim_id', '')}: {row.get('claim', '')}")
            lines.append(f"- score: {row.get('model_score')}")
            lines.append(f"- confidence: {row.get('confidence')}")
            lines.append(f"- source ids: {', '.join(row.get('source_ids') or [])}")
            lines.append(f"- domains: {', '.join(row.get('domains') or [])}")
            lines.append(f"- counter evidence: {', '.join(row.get('contradicting_quote_ids') or []) or row.get('counter_evidence', '')}")
            lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description="Score evidence-ledger claims and classify them.")
    parser.add_argument("claims")
    parser.add_argument("--sources", default="")
    parser.add_argument("--out", default="scored-claims.jsonl")
    parser.add_argument("--model-map", default="")
    args = parser.parse_args()

    source_rows = load_jsonl(Path(args.sources)) if args.sources else []
    sources = {row.get("source_id"): row for row in source_rows if row.get("source_id")}
    claims = load_jsonl(Path(args.claims))
    scored = [score_claim(dict(row), sources) for row in claims]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for row in scored:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    if args.model_map:
        write_model_map(scored, Path(args.model_map))

    print(f"wrote {len(scored)} scored claims to {out}")

if __name__ == "__main__":
    main()
