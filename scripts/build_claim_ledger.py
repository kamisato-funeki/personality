#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

CLAIM_RE = re.compile(r"^-\s*claim\s*:\s*(.+)$", re.I)
FIELD_RE = re.compile(r"^\s{2,}([a-zA-Z0-9_-]+)\s*:\s*(.+)$")

def split_list(value: str):
    value = value.strip()
    if not value:
        return []
    if value.startswith("["):
        try:
            parsed = json.loads(value)
            return parsed if isinstance(parsed, list) else [parsed]
        except Exception:
            pass
    return [item.strip() for item in re.split(r"[,;]", value) if item.strip()]

def parse_claim_blocks(path: Path):
    rows = []
    current = None
    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw.rstrip()
        m = CLAIM_RE.match(line)
        if m:
            if current:
                rows.append(current)
            current = {"claim": m.group(1).strip(), "_file": str(path)}
            continue
        if current:
            f = FIELD_RE.match(line)
            if f:
                key, value = f.group(1).strip(), f.group(2).strip()
                if key in {"source_ids", "quote_ids", "contradicting_quote_ids", "domains", "tags"}:
                    current[key] = split_list(value)
                elif key in {"cross_domain", "generativity", "distinctiveness", "boundary_clarity", "counter_model_clarity", "confidence"}:
                    try:
                        current[key] = float(value)
                    except ValueError:
                        current[key] = value
                else:
                    current[key] = value
    if current:
        rows.append(current)
    return rows

def main():
    parser = argparse.ArgumentParser(description="Build claim-ledger.jsonl from structured research markdown.")
    parser.add_argument("research_dir")
    parser.add_argument("--out", default="claim-ledger.jsonl")
    args = parser.parse_args()

    research_dir = Path(args.research_dir)
    rows = []
    for path in sorted(research_dir.glob("*.md")):
        rows.extend(parse_claim_blocks(path))

    normalized = []
    for index, row in enumerate(rows, 1):
        row.setdefault("claim_id", f"C{index:03d}")
        row.setdefault("claim_type", "mental_model_candidate")
        row.setdefault("source_ids", [])
        row.setdefault("quote_ids", [])
        row.setdefault("contradicting_quote_ids", [])
        row.setdefault("domains", [])
        row.setdefault("notes", f"extracted from {row.get('_file', '')}")
        row.pop("_file", None)
        normalized.append(row)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for row in normalized:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"wrote {len(normalized)} claims to {out}")

if __name__ == "__main__":
    main()
