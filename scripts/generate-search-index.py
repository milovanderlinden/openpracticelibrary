#!/usr/bin/env python3
"""Generate search-index.json from Zola practice content."""

import json
import re
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content" / "practice"
OUTPUT = ROOT / "static" / "search-index.json"


def parse_frontmatter(text: str) -> dict:
    match = re.match(r"^(?:---|\+\+\+)\r?\n(.*?)\r?\n(?:---|\+\+\+)\r?\n", text, re.DOTALL)
    if not match:
        return {}

    raw = match.group(1)
    if text.startswith("---"):
        if yaml is None:
            raise SystemExit("PyYAML is required to parse YAML front matter: run via `uv run` or `pip install pyyaml`")
        return yaml.safe_load(raw) or {}

    data: dict = {}
    section: str | None = None
    for line in raw.splitlines():
        if line.startswith("[") and line.endswith("]"):
            section = line.strip("[]")
            continue
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"')
        if section:
            data.setdefault(section, {})
            data[section][key] = value
        else:
            data[key] = value
    return data


def main() -> None:
    practices = []
    for path in sorted(CONTENT.glob("*.md")):
        if path.name.startswith("_"):
            continue
        # a translation (<slug>.<lang>.md) is reached from its practice, not listed on its own
        if "." in path.stem:
            continue

        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        slug = path.stem
        extra = fm.get("extra", {}) or {}

        title = fm.get("title") or slug
        subtitle = extra.get("subtitle", "")
        mobius_tag = extra.get("mobiusTag", "")
        icon = extra.get("icon") or "/images/opl-logo.webp"
        tags = [
            str(tag).strip().lower()
            for tag in (extra.get("tags") or [])
            if tag and str(tag).strip()
        ]
        people = extra.get("people")
        time = extra.get("time")
        difficulty = extra.get("difficulty")

        entry = {
            "title": title,
            "subtitle": subtitle,
            "slug": slug,
            "path": f"/practice/{slug}/",
            "mobiusTag": mobius_tag,
            "tags": tags,
            "icon": icon,
        }
        if people:
            entry["people"] = str(people)
        if time:
            entry["time"] = str(time)
        if difficulty:
            entry["difficulty"] = str(difficulty)

        practices.append(entry)

    OUTPUT.write_text(json.dumps({"practices": practices}, indent=2), encoding="utf-8")
    tagged = sum(1 for p in practices if p["mobiusTag"])
    print(f"Wrote {len(practices)} entries ({tagged} with mobiusTag) to {OUTPUT}")


if __name__ == "__main__":
    main()
