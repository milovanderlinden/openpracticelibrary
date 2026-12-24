#!/usr/bin/env python3
"""List translations that are missing their source date or are older than the English page.

A translation <slug>.<lang>.md records in extra.translated_from the `updated` date of the English page it
was translated from. When the English page is updated later, the translation is out of date: it is listed
here, so it can be brought up to date. Only reports; it never stops the build (use --strict for that).

Usage: scripts/check-translations.py [--strict]
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module

index = import_module("generate-search-index")
ROOT = index.ROOT


def updated(fm: dict) -> str:
    return str(fm.get("updated") or fm.get("date") or "")[:10]


def main() -> int:
    problems = []
    for lang in index.LANGS[1:]:
        for path in sorted((ROOT / "content").rglob(f"*.{lang}.md")):
            source = path.with_name(path.name.replace(f".{lang}.md", ".md"))
            if not source.exists():
                continue                       # a page that only exists in this language
            fm = index.parse_frontmatter(path.read_text(encoding="utf-8"))
            if fm.get("render", True) is False or not fm.get("title"):
                continue
            src_date = updated(index.parse_frontmatter(source.read_text(encoding="utf-8")))
            done = str((fm.get("extra") or {}).get("translated_from") or "")[:10]
            if not src_date:
                continue                       # an English page without a date, such as a tag list
            rel = path.relative_to(ROOT)
            if not done:
                problems.append(f"{rel}: no extra.translated_from (English updated {src_date})")
            elif src_date and done < src_date:
                problems.append(f"{rel}: translated from {done}, English updated {src_date}")
    if problems:
        print(f"{len(problems)} translation(s) to check:")
        for p in problems:
            print("  " + p)
    else:
        print("All translations are up to date with their English page.")
    return 1 if problems and "--strict" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
