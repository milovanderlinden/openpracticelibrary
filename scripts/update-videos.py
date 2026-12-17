#!/usr/bin/env python3
"""Maintain data/videos.json, the details shown for every YouTube video used in the content.

  python3 scripts/update-videos.py                  add videos that are new in the content
  python3 scripts/update-videos.py --refresh        look up the details of all videos again
  python3 scripts/update-videos.py --videos DIR     register the local copies found in DIR

Looking up details needs yt-dlp (or YT_DLP pointing to it) and internet access; nothing is
downloaded. Local copies are named <id>.mp4, with optional captions in <id>.<language>.vtt.
A copy is only registered when the video has a Creative Commons license, or when "permission"
in data/videos.json says who allowed it. Fill that in by hand; it survives a refresh.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "videos.json"
COMPONENT = re.compile(r'<youtube\s+id="([A-Za-z0-9_-]{11})')


def ids_in_content() -> list[str]:
    found: set[str] = set()
    for path in (ROOT / "content").rglob("*.md"):
        found.update(COMPONENT.findall(path.read_text(encoding="utf-8")))
    return sorted(found)


def format_duration(seconds: float | None) -> str:
    if not seconds:
        return ""
    minutes, secs = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02}:{secs:02}" if hours else f"{minutes}:{secs:02}"


def look_up(video_id: str) -> dict | None:
    """Details from YouTube; None when the lookup itself failed."""
    result = subprocess.run(
        [os.environ.get("YT_DLP", "yt-dlp"), "--skip-download", "--no-warnings",
         "--ignore-no-formats-error", "-J", "--", video_id],
        capture_output=True, text=True, check=False,
    )
    try:
        info = json.loads(result.stdout)
    except json.JSONDecodeError:
        print(f"{video_id}: lookup failed: {result.stderr.strip()[-200:]}", file=sys.stderr)
        return None
    return details(info)


def details(info: dict) -> dict:
    if not info.get("channel"):  # removed or private: YouTube only returns a placeholder title
        return {"available": False}
    return {
        "available": True,
        "title": info["title"],
        "channel": info["channel"],
        "duration": format_duration(info.get("duration")),
        "license": info.get("license") or "Standard YouTube License",
    }


def sha256(path: Path) -> str:
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def register_local(videos: dict[str, dict], folder: Path) -> None:
    for video_id, video in videos.items():
        video.pop("local", None)
        path = folder / f"{video_id}.mp4"
        if not path.is_file():
            continue
        if "Creative Commons" not in video.get("license", "") and not video.get("permission"):
            print(f"{video_id}: skipped, no free license and no permission recorded", file=sys.stderr)
            continue
        captions = sorted(p.name.split(".")[-2] for p in folder.glob(f"{video_id}.*.vtt"))
        video["local"] = {"sha256": sha256(path), "captions": captions}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--videos", type=Path, metavar="DIR")
    args = parser.parse_args()
    if args.videos and not args.videos.is_dir():
        parser.error(f"{args.videos} is not a folder")

    videos: dict[str, dict] = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else {}
    used = ids_in_content()
    failed = False
    for video_id in used:
        if video_id in videos and not args.refresh:
            continue
        found = look_up(video_id)
        if found is None:
            failed = True
            continue
        # Keep the last known title of a video that has since disappeared
        videos[video_id] = {**videos.get(video_id, {}), **found}
    if args.videos:
        register_local(videos, args.videos)

    unused = sorted(videos.keys() - set(used))
    if unused:
        print(f"No longer used in the content: {', '.join(unused)}")
    DATA.write_text(
        json.dumps(dict(sorted(videos.items())), indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        f"{len(used)} videos in the content, "
        f"{sum(not v.get('available', True) for v in videos.values())} gone from YouTube, "
        f"{sum('local' in v for v in videos.values())} available locally"
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
