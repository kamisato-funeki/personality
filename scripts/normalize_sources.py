#!/usr/bin/env python3
import argparse
import hashlib
import json
from datetime import date
from pathlib import Path

QUALITY = {
    "primary_local": 1.00,
    "primary_book": 0.95,
    "primary_essay": 0.95,
    "primary_interview": 0.90,
    "primary_video": 0.90,
    "primary_social": 0.75,
    "official_material": 0.80,
    "authorized_biography": 0.75,
    "peer_commentary": 0.65,
    "high_quality_profile": 0.60,
    "secondary_analysis": 0.45,
    "summary": 0.25,
    "unverified": 0.10,
}

TEXT_EXTENSIONS = {".md", ".txt", ".srt", ".vtt", ".csv", ".json", ".html"}

def source_id_for(path: Path, index: int) -> str:
    digest = hashlib.sha1(str(path).encode("utf-8")).hexdigest()[:6].upper()
    return f"S{index:03d}-{digest}"

def infer_type(path: Path, default_type: str) -> str:
    parts = {p.lower() for p in path.parts}
    name = path.name.lower()
    if "local" in parts:
        return "primary_local"
    if "transcript" in parts or "interview" in name or "podcast" in name:
        return "primary_interview"
    if "book" in parts or "book" in name:
        return "primary_book"
    if "essay" in parts or "article" in parts:
        return "primary_essay"
    if "secondary" in parts:
        return "secondary_analysis"
    return default_type

def iter_files(input_path: Path):
    if input_path.is_file():
        yield input_path
    else:
        for path in sorted(input_path.rglob("*")):
            if path.is_file() and path.suffix.lower() in TEXT_EXTENSIONS:
                yield path

def main():
    parser = argparse.ArgumentParser(description="Normalize local source files into sources.jsonl.")
    parser.add_argument("input", help="file or directory to scan")
    parser.add_argument("--out", default="sources.jsonl")
    parser.add_argument("--default-type", default="secondary_analysis", choices=sorted(QUALITY))
    parser.add_argument("--base-url", default="")
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    rows = []
    for index, path in enumerate(iter_files(input_path), 1):
        source_type = infer_type(path, args.default_type)
        rows.append({
            "source_id": source_id_for(path, index),
            "title": path.stem.replace("-", " ").replace("_", " ").strip(),
            "author": "",
            "year": None,
            "url": args.base_url,
            "file": str(path),
            "source_type": source_type,
            "quality_score": QUALITY.get(source_type, 0.25),
            "accessed_at": date.today().isoformat(),
            "notes": "normalized from local file path",
        })

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"wrote {len(rows)} sources to {out}")

if __name__ == "__main__":
    main()
