#!/usr/bin/env python3
"""Download external practice images and rewrite content to use /images/ paths."""

from __future__ import annotations

import hashlib
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
IMAGES = ROOT / "static" / "images"

IMG_SRC_RE = re.compile(r'(<img\s+[^>]*src=")([^"]+)(")', re.IGNORECASE)
MD_IMG_RE = re.compile(r"(!\[[^\]]*\]\()([^)]+)(\))")
MD_LINK_IMG_RE = re.compile(
    r"(\[[^\]]*\]\()((https?://[^)]+\.(?:png|jpe?g|gif|webp|svg|bmp))(?:\?[^)]*)?)(\))",
    re.IGNORECASE,
)
PLAIN_URL_RE = re.compile(
    r"\((https?://[^\s)]+\.(?:png|jpe?g|gif|webp|svg|bmp)(?:\?[^\s)]*)?)\)"
)

JUMBOTRON_RE = re.compile(
    r"^(\s*jumbotron:\s*)(https?://\S+\.(?:png|jpe?g|gif|webp|svg|bmp)(?:\?\S*)?)\s*$",
    re.MULTILINE,
)

OPL_MEDIA_HOSTS = (
    "openpracticelibrary.github.io",
    "raw.githubusercontent.com",
    "github.com",
)


def clean_url(url: str) -> str:
    url = url.strip()
    if url.startswith('"'):
        url = url.split('"')[0]
    return url


def wikimedia_direct_url(url: str) -> str | None:
    """Convert Wikimedia thumbnail URLs to direct file URLs."""
    url = clean_url(url)
    if "upload.wikimedia.org" not in url or "/thumb/" not in url:
        return None
    match = re.search(
        r"(https://upload\.wikimedia\.org/wikipedia/commons/)thumb/"
        r"((?:[^/]+/){2}[^/]+)/",
        url,
    )
    if not match:
        return None
    return f"{match.group(1)}{match.group(2)}"


def basename_from_url(url: str) -> str:
    path = urlparse(clean_url(url)).path
    name = unquote(path.rstrip("/").split("/")[-1])
    return name.replace("/", "-")


def opl_media_raw_url(url: str) -> str | None:
    url = clean_url(url)
    if "openpracticelibrary.github.io/opl-media/" in url:
        path = unquote(url.split("/opl-media/", 1)[1].split("?")[0])
        parts = path.split("/")
        encoded = "/".join(quote(part, safe="/") for part in parts)
        return f"https://raw.githubusercontent.com/openpracticelibrary/opl-media/master/{encoded}"
    if "github.com/openpracticelibrary/opl-media/blob/" in url:
        match = re.search(r"github.com/openpracticelibrary/opl-media/blob/([^?]+)", url)
        if match:
            return f"https://raw.githubusercontent.com/openpracticelibrary/opl-media/{match.group(1)}"
    if "raw.githubusercontent.com/openpracticelibrary/opl-media/" in url:
        return re.sub(r"/refs/heads/", "/", url.split("?")[0])
    return None


def download_url(url: str) -> str:
    opl = opl_media_raw_url(url)
    if opl:
        return opl
    url = clean_url(url)
    wiki = wikimedia_direct_url(url)
    if wiki:
        return wiki
    return url.split("?")[0]


def safe_filename(name: str) -> str:
    name = re.sub(r'[<>:"|?*\\]', "-", name)
    name = name.strip(". ")
    return name or "image"


def find_existing(name: str) -> Path | None:
    direct = IMAGES / name
    if direct.is_file():
        return direct
    lower = IMAGES / name.lower()
    if lower.is_file():
        return lower
    for path in IMAGES.rglob(name):
        if path.is_file():
            return path
    for path in IMAGES.rglob(name.lower()):
        if path.is_file():
            return path
    return None


def fetch(url: str) -> bytes:
    request = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; OPL-localize-images/1.0)",
            "Accept": "image/*,*/*",
        },
    )
    with urlopen(request, timeout=60) as response:
        return response.read()


def ensure_local(url: str, cache: dict[str, str]) -> str | None:
    if url in cache:
        return cache[url]

    if not url.startswith("http"):
        return None

    basename = safe_filename(basename_from_url(url))
    existing = find_existing(basename)
    if existing:
        local = f"/images/{existing.relative_to(IMAGES).as_posix()}"
        cache[url] = local
        return local

    source = download_url(url)
    try:
        data = fetch(source)
    except (HTTPError, URLError, TimeoutError) as err:
        print(f"FAIL download {source}: {err}", file=sys.stderr)
        return None

    if len(data) < 100:
        print(f"SKIP tiny response {source}", file=sys.stderr)
        return None

    dest = IMAGES / basename
    if dest.exists():
        digest = hashlib.sha1(data).hexdigest()[:8]
        stem = dest.stem
        dest = IMAGES / f"{stem}-{digest}{dest.suffix}"

    dest.write_bytes(data)
    local = f"/images/{dest.relative_to(IMAGES).as_posix()}"
    cache[url] = local
    print(f"OK {basename} <- {source}")
    time.sleep(0.05)
    return local


def replace_external_urls(text: str, cache: dict[str, str]) -> tuple[str, int]:
    changes = 0

    def img_repl(match: re.Match[str]) -> str:
        nonlocal changes
        prefix, url, suffix = match.group(1), match.group(2), match.group(3)
        if url.startswith("/") or url.startswith("data:"):
            return match.group(0)
        local = ensure_local(url, cache)
        if not local:
            return match.group(0)
        changes += 1
        return f'{prefix}{local}{suffix}'

    text = IMG_SRC_RE.sub(img_repl, text)

    def md_img_repl(match: re.Match[str]) -> str:
        nonlocal changes
        prefix, url, suffix = match.group(1), match.group(2), match.group(3)
        if not url.startswith("http"):
            return match.group(0)
        local = ensure_local(url, cache)
        if not local:
            return match.group(0)
        changes += 1
        return f"{prefix}{local}{suffix}"

    text = MD_IMG_RE.sub(md_img_repl, text)
    text = MD_LINK_IMG_RE.sub(md_img_repl, text)

    def plain_repl(match: re.Match[str]) -> str:
        nonlocal changes
        url = match.group(1)
        local = ensure_local(url, cache)
        if not local:
            return match.group(0)
        changes += 1
        return f"({local})"

    text = PLAIN_URL_RE.sub(plain_repl, text)

    def jumbotron_repl(match: re.Match[str]) -> str:
        nonlocal changes
        prefix, url = match.group(1), match.group(2)
        local = ensure_local(url, cache)
        if not local:
            return match.group(0)
        changes += 1
        return f"{prefix}{local}"

    text = JUMBOTRON_RE.sub(jumbotron_repl, text)
    return text, changes


def main() -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    cache: dict[str, str] = {}
    files_changed = 0
    total_changes = 0

    for path in sorted(CONTENT.rglob("*.md")):
        original = path.read_text(encoding="utf-8")
        updated, changes = replace_external_urls(original, cache)
        if changes:
            path.write_text(updated, encoding="utf-8")
            files_changed += 1
            total_changes += changes

    print(
        f"Updated {files_changed} files with {total_changes} replacements; "
        f"{len(cache)} unique URLs localized"
    )


if __name__ == "__main__":
    main()
