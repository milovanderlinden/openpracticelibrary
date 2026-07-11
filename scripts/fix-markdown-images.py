#!/usr/bin/env python3
"""Fix markdown images so Zola/pulldown-cmark renders them reliably."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

MD_IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_LINE_RE = re.compile(r"^\s*</?[a-zA-Z]", re.IGNORECASE)


def encode_image_url(url: str) -> str:
    url = url.strip()
    if url.startswith("<") and url.endswith(">"):
        inner = url[1:-1]
        return "<" + quote(unquote(inner), safe="/:@") + ">"
    return quote(unquote(url), safe="/:@")


def fix_image_line(line: str) -> str:
    def repl(match: re.Match[str]) -> str:
        alt, url = match.group(1), match.group(2)
        return f"![{alt}]({encode_image_url(url)})"

    return MD_IMG_RE.sub(repl, line)


def is_markdown_image(line: str) -> bool:
    return line.strip().startswith("![")


def is_html_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    return bool(HTML_LINE_RE.match(stripped))


def process_text(text: str) -> tuple[str, int]:
    lines = text.splitlines()
    out: list[str] = []
    changes = 0

    for i, line in enumerate(lines):
        fixed = fix_image_line(line)
        if fixed != line:
            changes += 1

        if is_markdown_image(fixed):
            prev = out[-1].strip() if out else ""
            if prev and is_html_line(prev):
                out.append("")
                changes += 1

            out.append(fixed)

            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
            if nxt and is_html_line(nxt):
                out.append("")
                changes += 1
            continue

        out.append(fixed)

    result = "\n".join(out)
    if text.endswith("\n"):
        result += "\n"
    return result, changes


def main() -> None:
    files_changed = 0
    total_changes = 0

    for path in sorted(CONTENT.rglob("*.md")):
        original = path.read_text(encoding="utf-8")
        updated, changes = process_text(original)
        if changes:
            path.write_text(updated, encoding="utf-8")
            files_changed += 1
            total_changes += changes

    print(f"Updated {files_changed} files ({total_changes} fixes)")


if __name__ == "__main__":
    main()
