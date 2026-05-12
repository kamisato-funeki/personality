#!/usr/bin/env python3
import argparse
import json
from datetime import date
from pathlib import Path

def load_json(path: Path, default):
    if not path or not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))

def normalize_answer_map(data):
    if isinstance(data, dict):
        return data
    if isinstance(data, list):
        return {item.get("id"): item.get("answer", "") for item in data if isinstance(item, dict)}
    return {}

def contains_trait(answer: str, trait: str) -> bool:
    return trait.lower() in answer.lower()

def main():
    parser = argparse.ArgumentParser(description="Create or score a generated Skill benchmark report.")
    parser.add_argument("questions_json")
    parser.add_argument("--answers", default="", help="optional answers.json with id->answer or list of {id, answer}")
    parser.add_argument("--out", default="results.md")
    args = parser.parse_args()

    questions = load_json(Path(args.questions_json), [])
    answers = normalize_answer_map(load_json(Path(args.answers), {}) if args.answers else {})

    lines = ["# Benchmark Results", "", f"date: {date.today().isoformat()}", ""]
    total = 0
    passed = 0

    for q in questions:
        qid = q.get("id", "")
        category = q.get("category", "uncategorized")
        answer = answers.get(qid, "")
        lines.append(f"## {qid} - {category}")
        lines.append("")
        lines.append(f"**Question:** {q.get('question', '')}")
        lines.append("")
        if not answer:
            lines.append("Status: not answered yet")
            lines.append("")
            continue
        expected = q.get("expected_traits", [])
        forbidden = q.get("forbidden_traits", [])
        missing = [t for t in expected if not contains_trait(answer, t)]
        forbidden_hits = [t for t in forbidden if contains_trait(answer, t)]
        ok = not missing and not forbidden_hits
        total += 1
        passed += int(ok)
        lines.append(f"Status: {'pass' if ok else 'fail'}")
        if missing:
            lines.append(f"Missing expected traits: {', '.join(missing)}")
        if forbidden_hits:
            lines.append(f"Forbidden traits present: {', '.join(forbidden_hits)}")
        lines.append("")

    if total:
        lines.insert(4, f"answered: {total}; passed: {passed}; pass_rate: {passed / total:.2%}")
        lines.insert(5, "")
    else:
        lines.insert(4, "answered: 0; run the benchmark manually, save answers, then rerun with --answers")
        lines.insert(5, "")

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out)

if __name__ == "__main__":
    main()
