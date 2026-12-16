#!/usr/bin/env python3
"""Package one 20-page comic chapter into a ZIP file (standard library only)."""
from __future__ import annotations
import argparse
import re
import sys
import zipfile
from pathlib import Path

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
PAGE_RE = re.compile(r"^(\d{2})(?:-[a-z0-9-]+)?(\.png|\.jpg|\.jpeg|\.webp)$", re.IGNORECASE)

def collect_pages(folder: Path) -> list[Path]:
    pages: dict[int, Path] = {}
    for path in folder.iterdir():
        if not path.is_file():
            continue
        match = PAGE_RE.match(path.name)
        if match and path.suffix.lower() in IMAGE_EXTENSIONS:
            number = int(match.group(1))
            if number in pages:
                raise ValueError(f"More than one image found for page {number:02d}.")
            pages[number] = path
    expected, actual = set(range(1, 21)), set(pages)
    missing, extra = sorted(expected - actual), sorted(actual - expected)
    if missing or extra:
        parts = []
        if missing: parts.append("missing pages: " + ", ".join(f"{n:02d}" for n in missing))
        if extra: parts.append("unexpected page numbers: " + ", ".join(map(str, extra)))
        raise ValueError("; ".join(parts))
    return [pages[n] for n in range(1, 21)]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter_folder", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    folder = args.chapter_folder.expanduser().resolve()
    if not folder.is_dir():
        print(f"Error: not a folder: {folder}", file=sys.stderr)
        return 2
    try:
        pages = collect_pages(folder)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    chapter_name = folder.name
    output = args.output.expanduser().resolve() if args.output else folder.parent / f"{chapter_name}.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for page in pages:
            archive.write(page, arcname=f"{chapter_name}/{page.name}")
        notes = folder / "chapter-notes.md"
        if notes.is_file():
            archive.write(notes, arcname=f"{chapter_name}/chapter-notes.md")
    print(f"Created {output} with {len(pages)} comic pages.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
