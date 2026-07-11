#!/usr/bin/env python3
"""Convert HTML <img> tags in markdown content to markdown image syntax."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.IGNORECASE)


def escape_md_alt(text: str) -> str:
    return text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def img_to_markdown(tag: str) -> str | None:
    src_match = re.search(r'\bsrc="([^"]+)"', tag, re.IGNORECASE)
    if not src_match:
        return None

    src = quote(unquote(src_match.group(1)), safe="/:@")
    alts = re.findall(r'\balt="([^"]*)"', tag, re.IGNORECASE)
    alt = ""
    for value in reversed(alts):
        value = html.unescape(value.strip())
        if value:
            alt = value
            break

    if alt:
        return f"![{escape_md_alt(alt)}]({src})"
    return f"![]({src})"


def convert_text(text: str) -> tuple[str, int]:
    changes = 0

    def repl(match: re.Match[str]) -> str:
        nonlocal changes
        md = img_to_markdown(match.group(0))
        if md is None:
            return match.group(0)
        changes += 1
        return md

    return IMG_TAG_RE.sub(repl, text), changes


def main() -> None:
    files_changed = 0
    total_changes = 0
    skipped: list[str] = []

    for path in sorted(CONTENT.rglob("*.md")):
        original = path.read_text(encoding="utf-8")
        updated, changes = convert_text(original)
        if changes:
            path.write_text(updated, encoding="utf-8")
            files_changed += 1
            total_changes += changes
        elif "<img" in original.lower():
            skipped.append(str(path.relative_to(ROOT)))

    print(f"Updated {files_changed} files with {total_changes} image conversions")
    if skipped:
        print(f"Skipped {len(skipped)} files with unconverted <img> tags:", file=sys.stderr)
        for item in skipped:
            print(f"  {item}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
