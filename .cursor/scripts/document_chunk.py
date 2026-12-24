#!/usr/bin/env python3
"""Markdown stats, outline, extract, and split. Convert checks for pandoc.

Usage:
    python3 .cursor/scripts/document_chunk.py stats PATH.md
    python3 .cursor/scripts/document_chunk.py outline PATH.md [--split-level 2]
    python3 .cursor/scripts/document_chunk.py extract PATH.md --section "Heading"
    python3 .cursor/scripts/document_chunk.py split PATH.md --out-dir DIR --level 2
    python3 .cursor/scripts/document_chunk.py doctor
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def split_front_matter(text: str) -> tuple[str, str]:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[: end + 5], text[end + 5 :]
    return "", text


def iter_headings(body: str) -> list[dict]:
    rows = []
    fence = False
    lines = body.splitlines()
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            fence = not fence
            continue
        if fence:
            continue
        match = HEADING.match(line)
        if match:
            rows.append({"level": len(match.group(1)), "text": match.group(2).strip(), "line": i})
    for idx, row in enumerate(rows):
        start = row["line"]
        end = rows[idx + 1]["line"] - 1 if idx + 1 < len(rows) else len(lines)
        row["line_start"] = start
        row["line_end"] = end
    return rows


def cmd_stats(path: Path) -> int:
    text = read_text(path)
    _, body = split_front_matter(text)
    lines = body.splitlines()
    payload = {
        "path": str(path),
        "lines": len(lines),
        "bytes": len(body.encode("utf-8")),
        "headings": len(iter_headings(body)),
        "navigate_recommended": len(lines) > 800 or len(body.encode("utf-8")) > 40_000,
        "split_recommended": len(lines) > 1200,
    }
    print(json.dumps(payload, indent=2))
    return 0


def cmd_outline(path: Path, split_level: int) -> int:
    text = read_text(path)
    _, body = split_front_matter(text)
    headings = [h for h in iter_headings(body) if h["level"] <= split_level or True]
    print(json.dumps({"path": str(path), "split_level": split_level, "headings": headings}, indent=2))
    return 0


def cmd_extract(path: Path, section: str) -> int:
    text = read_text(path)
    _, body = split_front_matter(text)
    lines = body.splitlines()
    headings = iter_headings(body)
    match = next((h for h in headings if h["text"] == section), None)
    if match is None:
        match = next((h for h in headings if section.lower() in h["text"].lower()), None)
    if match is None:
        print(f"section not found: {section}", file=sys.stderr)
        return 1
    chunk = "\n".join(lines[match["line_start"] - 1 : match["line_end"]])
    print(chunk)
    return 0


def slug(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")
    return cleaned or "section"


def cmd_split(path: Path, out_dir: Path, level: int) -> int:
    text = read_text(path)
    fm, body = split_front_matter(text)
    lines = body.splitlines()
    headings = [h for h in iter_headings(body) if h["level"] == level]
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    if not headings:
        dest = out_dir / f"{path.stem}_part-01.md"
        dest.write_text(text, encoding="utf-8")
        written.append(str(dest))
    else:
        first = headings[0]["line"]
        parts = []
        if first > 1 and any(line.strip() for line in lines[: first - 1]):
            parts.append(("preamble", 1, first - 1))
        for idx, heading in enumerate(headings):
            end = headings[idx + 1]["line"] - 1 if idx + 1 < len(headings) else len(lines)
            parts.append((heading["text"], heading["line"], end))
        for i, (title, start, end) in enumerate(parts, 1):
            chunk_body = "\n".join(lines[start - 1 : end]).strip() + "\n"
            if not chunk_body.strip():
                continue
            dest = out_dir / f"{path.stem}_part-{i:02d}_{slug(title)}.md"
            dest.write_text((fm + "\n" if fm else "") + chunk_body, encoding="utf-8")
            written.append(str(dest))
    print(json.dumps({"wrote": written}, indent=2))
    return 0


def cmd_doctor() -> int:
    pandoc = shutil.which("pandoc")
    payload = {
        "pandoc": {"available": bool(pandoc), "path": pandoc},
        "python": sys.version.split()[0],
    }
    print(json.dumps(payload, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_stats = sub.add_parser("stats")
    p_stats.add_argument("path")
    p_outline = sub.add_parser("outline")
    p_outline.add_argument("path")
    p_outline.add_argument("--split-level", type=int, default=2)
    p_extract = sub.add_parser("extract")
    p_extract.add_argument("path")
    p_extract.add_argument("--section", required=True)
    p_split = sub.add_parser("split")
    p_split.add_argument("path")
    p_split.add_argument("--out-dir", required=True)
    p_split.add_argument("--level", type=int, default=2)
    sub.add_parser("doctor")
    args = parser.parse_args(argv)
    if args.cmd == "stats":
        return cmd_stats(Path(args.path))
    if args.cmd == "outline":
        return cmd_outline(Path(args.path), args.split_level)
    if args.cmd == "extract":
        return cmd_extract(Path(args.path), args.section)
    if args.cmd == "split":
        return cmd_split(Path(args.path), Path(args.out_dir), args.level)
    return cmd_doctor()


if __name__ == "__main__":
    sys.exit(main())
