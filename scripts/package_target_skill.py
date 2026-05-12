#!/usr/bin/env python3
import argparse
import zipfile
from pathlib import Path

MAX_BYTES = 15 * 1024 * 1024

def main():
    parser = argparse.ArgumentParser(description="Package a generated target Skill directory as skill.zip.")
    parser.add_argument("target_dir")
    parser.add_argument("--out", default="dist")
    args = parser.parse_args()

    target_dir = Path(args.target_dir).resolve()
    if not target_dir.exists() or not target_dir.is_dir():
        raise SystemExit(f"not a directory: {target_dir}")
    if not (target_dir / "SKILL.md").exists():
        raise SystemExit(f"SKILL.md not found in {target_dir}")

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / "skill.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(target_dir.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(target_dir.parent))

    size = zip_path.stat().st_size
    print(f"wrote {zip_path} ({size} bytes)")
    if size > MAX_BYTES:
        raise SystemExit("package exceeds 15 MB skill upload limit")

if __name__ == "__main__":
    main()
