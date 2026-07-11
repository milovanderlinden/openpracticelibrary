#!/usr/bin/env python3
"""Replace YouTube iframe embed blocks with the youtube shortcode."""

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"

EMBED_BLOCK = re.compile(
    r'<div class="media-embed aspect-video my-4 overflow-hidden rounded-lg shadow">\s*'
    r'<iframe\b[^>]*\bsrc="https://www\.youtube\.com/embed/([^"?]+)(?:\?[^"]*)?"'
    r'[^>]*\btitle="([^"]*)"[^>]*></iframe>\s*'
    r"</div>",
    re.IGNORECASE | re.DOTALL,
)


def to_shortcode(video_id: str, title: str) -> str:
    title = html.unescape(title).strip()
    if not title or title == "YouTube video":
        return f'{{{{ youtube(id="{video_id}") }}}}'
    if '"' in title:
        escaped = title.replace("'", "&#39;")
        return f"{{{{ youtube(id=\"{video_id}\", title='{escaped}') }}}}"
    escaped = title.replace('"', '\\"')
    return f'{{{{ youtube(id="{video_id}", title="{escaped}") }}}}'


def migrate_text(text: str) -> tuple[str, int]:
    count = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal count
        count += 1
        return to_shortcode(match.group(1), match.group(2))

    return EMBED_BLOCK.sub(replace, text), count


def main() -> None:
    total_files = 0
    total_embeds = 0

    for path in sorted(CONTENT.rglob("*.md")):
        original = path.read_text(encoding="utf-8")
        updated, count = migrate_text(original)
        if count:
            updated = re.sub(
                r"(\{\{ youtube\([^)]*\) \}\})(\{\{ youtube)",
                r"\1\n\n\2",
                updated,
            )
            while re.search(r"(\{\{ youtube\([^)]*\) \}\})(\{\{ youtube)", updated):
                updated = re.sub(
                    r"(\{\{ youtube\([^)]*\) \}\})(\{\{ youtube)",
                    r"\1\n\n\2",
                    updated,
                )
            path.write_text(updated, encoding="utf-8")
            total_files += 1
            total_embeds += count
            print(f"{path.relative_to(ROOT)}: {count}")

    print(f"\nMigrated {total_embeds} embed(s) in {total_files} file(s)")


if __name__ == "__main__":
    main()
