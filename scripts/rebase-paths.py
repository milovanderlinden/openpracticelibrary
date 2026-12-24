#!/usr/bin/env python3
"""Move a built site under a path prefix, such as /openpracticelibrary/ on GitHub Pages.

The site and its content link with root-relative paths ("/images/...", "/practice/..."), which
only work when the site is served from the root of a host. This rewrites those paths in the
built files in public/, so the same build also works from a sub-path.

Usage: scripts/rebase-paths.py /openpracticelibrary [public]
"""

import re
import sys
from pathlib import Path

# A root-relative path: one slash, then not a second slash (which would be a protocol-relative URL).
ROOT_PATH = r"/(?!/)"

# Attributes in HTML whose value is a URL, including data-* attributes such as data-index-url.
HTML_ATTRIBUTE = re.compile(
    r'(\s(?:href|src|action|poster|content|data-[a-z-]+)=["\'])' + ROOT_PATH
)
# The other candidates in a srcset after a comma.
SRCSET_ENTRY = re.compile(r'(,\s*)' + ROOT_PATH)
SRCSET = re.compile(r'(\ssrcset=["\'])([^"\']*)')
# url(/...) in inline styles, with or without quotes (also HTML-escaped ones).
CSS_URL = re.compile(r'(url\((?:["\']|&quot;|&#x27;)?)' + ROOT_PATH)
# <meta http-equiv="refresh" content="0; url=/...">
REFRESH = re.compile(r'(;\s*url=)' + ROOT_PATH)
# the script in Zola's redirect page for an alias
REDIRECT_TARGET = re.compile(r'(const target = ")' + ROOT_PATH)
# JSON string values and string literals in scripts that start with a root-relative path.
STRING = re.compile(r'(["`])' + r"/(?=(?:images|practice|tags|downloads|blog|page|learn|perspective|search-index|es|nl)\b)")


def rebase_html(text: str, prefix: str) -> str:
    text = HTML_ATTRIBUTE.sub(rf"\1{prefix}/", text)
    text = SRCSET.sub(
        lambda m: m.group(1) + SRCSET_ENTRY.sub(rf"\1{prefix}/", m.group(2)), text
    )
    text = CSS_URL.sub(rf"\1{prefix}/", text)
    text = REDIRECT_TARGET.sub(rf"\1{prefix}/", text)
    return REFRESH.sub(rf"\1{prefix}/", text)


def rebase_strings(text: str, prefix: str) -> str:
    return STRING.sub(rf"\1{prefix}/", text)


def main() -> None:
    if not sys.argv[1].strip("/"):
        print("No path prefix: the site is served from the root, nothing to change")
        return
    prefix = "/" + sys.argv[1].strip("/")
    public = Path(sys.argv[2] if len(sys.argv) > 2 else "public")
    changed = 0
    for path in public.rglob("*"):
        if path.suffix == ".html":
            rebase = rebase_html
        elif path.suffix in (".js", ".json"):
            rebase = rebase_strings
        elif path.suffix == ".css":
            rebase = lambda text, prefix: CSS_URL.sub(rf"\1{prefix}/", text)
        else:
            continue
        text = path.read_text(encoding="utf-8")
        new = rebase(text, prefix)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"Rebased {changed} files under {prefix}/")


if __name__ == "__main__":
    main()
