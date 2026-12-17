#!/usr/bin/env python3
"""Make the images in static/images small and free of metadata.

  uv run python scripts/optimize-images.py

Converts PNG, JPEG, GIF and TIFF to WebP and updates the references to them. Photos are limited
to 1600 pixels wide, other images (diagrams with small text) to 2400. Metadata such as the
camera, date and GPS location is dropped. An image is kept as it is when WebP would be larger,
unless it has metadata. WebP files without metadata are left alone, so running it again is safe.
"""

from __future__ import annotations

import io
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from urllib.parse import quote, unquote

from PIL import Image, ImageCms, ImageOps, ImageSequence

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "static" / "images"
CONVERT = {".png", ".jpg", ".jpeg", ".gif", ".tif", ".tiff", ".webp"}
PHOTO_WIDTH, GRAPHIC_WIDTH = 1600, 2400
TEXT_FOLDERS = ("content", "data", "templates", "static/js", "styles")
TEXT_SUFFIXES = {".md", ".json", ".html", ".toml", ".js", ".css", ".yaml"}
METADATA = ("exif", "xmp", "XML:com.adobe.xmp", "photoshop", "comment")

Image.MAX_IMAGE_PIXELS = None  # these are our own files


def to_srgb(image: Image.Image) -> Image.Image:
    """Colors for the web, so the embedded color profile can go."""
    profile = image.info.get("icc_profile")
    alpha = "A" in image.getbands() or "transparency" in image.info
    if profile:
        try:
            source = image if image.mode in ("RGB", "CMYK", "L") else image.convert("RGB")
            rgb = ImageCms.profileToProfile(
                source, ImageCms.ImageCmsProfile(io.BytesIO(profile)),
                ImageCms.createProfile("sRGB"), outputMode="RGB",
            )
            if alpha:
                rgb.putalpha(image.convert("RGBA").getchannel("A"))
            return rgb
        except ImageCms.PyCMSError:
            pass  # damaged profile
    return image.convert("RGBA" if alpha else "RGB")


def encode(image: Image.Image, **options) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", method=6, **options)
    return buffer.getvalue()


def to_webp(path: Path) -> bytes | None:
    """WebP bytes, or None when the file should stay as it is."""
    with Image.open(path) as image:
        has_metadata = bool(image.getexif()) or any(key in image.info for key in METADATA)
        if image.format == "WEBP" and (not has_metadata or image.is_animated):
            return None
        photo = image.format in ("JPEG", "MPO", "WEBP")
        if getattr(image, "is_animated", False) and image.format == "GIF":
            frames, durations = [], []
            for frame in ImageSequence.Iterator(image):
                durations.append(frame.info.get("duration", 100))
                frames.append(frame.convert("RGBA"))
            data = encode(
                frames[0], save_all=True, append_images=frames[1:], duration=durations,
                loop=image.info.get("loop", 0), quality=75,
            )
            return data if has_metadata or len(data) < path.stat().st_size else None
        picture = to_srgb(ImageOps.exif_transpose(image))
    width = PHOTO_WIDTH if photo else GRAPHIC_WIDTH
    if picture.width > width:
        picture = picture.resize((width, round(picture.height * width / picture.width)), Image.Resampling.LANCZOS)
    if max(picture.size) > 16383:  # the most WebP can hold
        picture.thumbnail((16383, 16383), Image.Resampling.LANCZOS)
    picture.info.clear()
    data = encode(picture, quality=75 if photo else 80, use_sharp_yuv=True)
    if not photo:  # flat graphics are often smaller, and always sharper, without loss
        data = min(data, encode(picture, lossless=True, quality=100), key=len)
    return data if has_metadata or len(data) < path.stat().st_size else None


def convert(path: Path) -> tuple[Path, bytes | None, str]:
    try:
        return path, to_webp(path), ""
    except Exception as error:  # report it and go on with the others
        return path, None, str(error)


def update_references(renamed: dict[str, str]) -> int:
    """Point everything that uses images/<old> to images/<new>."""
    names = {variant: new for old, new in renamed.items() for variant in {old, quote(old), quote(old, safe="/()'&,!+@~")}}
    if not names:
        return 0
    pattern = re.compile(
        r"(?<![\w-])images/(" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")(?![\w.-]*\w)"
    )
    files = [p for d in TEXT_FOLDERS for p in (ROOT / d).rglob("*") if p.suffix in TEXT_SUFFIXES]
    total = 0
    for file in [*files, ROOT / "config.toml", ROOT / "scripts" / "generate-search-index.py"]:
        text = file.read_text(encoding="utf-8")

        def replace(match: re.Match[str]) -> str:
            old, new = match.group(1), names[match.group(1)]
            return "images/" + (quote(new) if unquote(old) != old else new)

        updated, count = pattern.subn(replace, text)
        if count:
            file.write_text(updated, encoding="utf-8")
            total += count
    return total


def main() -> int:
    paths = sorted(
        p for p in IMAGES.rglob("*")
        if p.is_file() and p.suffix.lower() in CONVERT and "scaled" not in p.parts
    )
    before = sum(p.stat().st_size for p in paths)
    renamed: dict[str, str] = {}
    after = converted = failed = 0
    with ProcessPoolExecutor(os.cpu_count()) as pool:
        for path, data, error in pool.map(convert, paths):
            if error:
                failed += 1
                print(f"{path.relative_to(ROOT)}: {error}", file=sys.stderr)
            if data is None:
                after += path.stat().st_size
                continue
            target = path.with_suffix(".webp")
            if target != path and target.exists():  # for example photo.png next to photo.jpg
                target = path.with_name(f"{path.stem}-{path.suffix[1:].lower()}.webp")
            target.write_bytes(data)
            after += len(data)
            converted += 1
            if target != path:
                path.unlink()
                renamed[path.relative_to(IMAGES).as_posix()] = target.relative_to(IMAGES).as_posix()
    references = update_references(renamed)
    print(f"{converted} of {len(paths)} images converted, {before / 1e6:.1f} MB to {after / 1e6:.1f} MB, "
          f"{references} references updated")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
