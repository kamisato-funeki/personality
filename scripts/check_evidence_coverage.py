#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

MODEL_RE = re.compile(r"^###\s+Model\s+\d+\s*:\s*(.+)$", re.M)
REQUIRED_TERMS = {
    "claim ids": ["claim ids", "claim id", "claims"],
    "evidence": ["evidence", "source ids", "quote ids"],
    "counter-evidence": ["counter-evidence", "counter evidence", "opposing", "contradict"],
    "failure mode": ["failure mode", "do not use", "boundary"],
    "confidence": ["confidence"],
}

def load_ledger(path: Path):
    if not path or not path.exists():
        return []
    rows = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows

def blocks(text):
    matches = list(MODEL_RE.finditer(text))
    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        yield match.group(1), text[start:end]

def has_any(text, terms):
    lower = text.lower()
    return any(term in lower for term in terms)

def main():
    parser = argparse.ArgumentParser(description="Check that generated Skill models include evidence coverage.")
    parser.add_argument("skill_md")
    parser.add_argument("--ledger", default="")
    args = parser.parse_args()

    text = Path(args.skill_md).read_text(encoding="utf-8")
    model_blocks = list(blocks(text))
    failed = False

    if not model_blocks:
        print("FAIL: no `### Model N:` sections found")
        raise SystemExit(1)

    for idx, (title, block) in enumerate(model_blocks, 1):
        missing = [name for name, terms in REQUIRED_TERMS.items() if not has_any(block, terms)]
        if missing:
            print(f"FAIL: model {idx} missing {', '.join(missing)}")
            failed = True
        else:
            print(f"PASS: model {idx} evidence coverage")

    if args.ledger:
        rows = load_ledger(Path(args.ledger))
        core = [r for r in rows if r.get("classification") == "core_mental_model"]
        weak = [r for r in core if not r.get("source_ids") or not (r.get("contradicting_quote_ids") or r.get("counter_evidence") or r.get("failure_mode"))]
        if weak:
            print(f"FAIL: {len(weak)} core ledger claims lack sources or counter-model data")
            failed = True
        else:
            print(f"PASS: ledger core claims have source and counter-model data ({len(core)} checked)")

    if failed:
        raise SystemExit(1)
    print("PASS: evidence coverage checks passed")

if __name__ == "__main__":
    main()
