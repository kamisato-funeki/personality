#!/usr/bin/env python3
import argparse
import re
from pathlib import Path

SECTION_PATTERNS = {
    "activation contract": r"##\s+Activation contract",
    "question router": r"##\s+Question router",
    "agentic protocol": r"##\s+Agentic protocol",
    "core mental models": r"##\s+Core mental models",
    "decision heuristics": r"##\s+Decision heuristics",
    "counter-models": r"##\s+Counter-models",
    "source quality summary": r"##\s+Source quality summary",
    "benchmark pack": r"##\s+Benchmark pack",
    "skill card": r"##\s+Skill card",
    "honest boundaries": r"##\s+Honest boundaries",
}

KIND_REQUIRED = {
    "advisory-board": ["## Advisory-board protocol", "Board views", "minority report"],
    "person": [],
    "topic": [],
    "team": [],
}

def count(pattern, text):
    return len(re.findall(pattern, text, re.I | re.M))

def main():
    parser = argparse.ArgumentParser(description="Quality checks for generated target Skills.")
    parser.add_argument("skill_md")
    parser.add_argument("--kind", choices=sorted(KIND_REQUIRED), default="person")
    parser.add_argument("--min-models", type=int, default=3)
    parser.add_argument("--max-models", type=int, default=7)
    args = parser.parse_args()

    text = Path(args.skill_md).read_text(encoding="utf-8")
    failed = False

    for name, pattern in SECTION_PATTERNS.items():
        if re.search(pattern, text, re.I):
            print(f"PASS: {name}")
        else:
            print(f"FAIL: missing {name}")
            failed = True

    model_count = count(r"^###\s+Model\s+\d+\s*:", text)
    if args.min_models <= model_count <= args.max_models:
        print(f"PASS: model count {model_count}")
    else:
        print(f"FAIL: model count should be {args.min_models}-{args.max_models}, got {model_count}")
        failed = True

    heuristic_count = count(r"^###\s+Heuristic\s+\d+\s*:", text)
    if heuristic_count >= 1:
        print(f"PASS: heuristic count {heuristic_count}")
    else:
        print("WARN: no heuristic sections found")

    for required in KIND_REQUIRED.get(args.kind, []):
        if required.lower() in text.lower():
            print(f"PASS: kind requirement `{required}`")
        else:
            print(f"FAIL: missing kind requirement `{required}`")
            failed = True

    boundary_terms = ["does not represent", "low-confidence", "current facts", "private"]
    missing_boundary = [term for term in boundary_terms if term not in text.lower()]
    if missing_boundary:
        print(f"FAIL: honest boundaries missing terms: {', '.join(missing_boundary)}")
        failed = True
    else:
        print("PASS: honest boundary terms")

    if failed:
        raise SystemExit(1)
    print("PASS: skill quality checks passed")

if __name__ == "__main__":
    main()
