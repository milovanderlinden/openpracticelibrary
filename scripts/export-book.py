#!/usr/bin/env python3
"""Export Open Practice Library content to a structured book manuscript."""

from __future__ import annotations

import html
import json
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlparse, urlunparse

try:
    import yaml
except ImportError:
    yaml = None

try:
    import qrcode
except ImportError:
    qrcode = None

ROOT = Path(__file__).resolve().parents[1]
BOOK_DIR = ROOT / "book"
OUTPUT = BOOK_DIR / "output"
MANUSCRIPT = OUTPUT / "manuscript"
ASSETS = OUTPUT / "assets"
IMAGES_OUT = ASSETS / "images"
QR_OUT = ASSETS / "qr"

CONTENT = ROOT / "content"
PRACTICE_DIR = CONTENT / "practice"
BLOG_DIR = CONTENT / "blog"
MOBIUS_DIR = CONTENT / "mobius"
PAGE_DIR = CONTENT / "page"
AUTHORS_DIR = ROOT / "data" / "authors"
IMAGES_SRC = ROOT / "static" / "images"

YOUTUBE_COMPONENT = re.compile(
    r"\{\{\s*<youtube\s+id=\"([^\"]+)\"(?:\s+title=\"([^\"]*)\")?\s*/>\s*\}\}",
    re.IGNORECASE,
)
PODCAST_COMPONENT = re.compile(r"\{\{\s*<podcast\s+([^}]*?)\s*/>\s*\}\}")
VIMEO_COMPONENT = re.compile(
    r"\{\{\s*<vimeo\s+id=\"([^\"]+)\"(?:\s+title=\"([^\"]*)\")?\s*/>\s*\}\}",
    re.IGNORECASE,
)
CONTENT_CIRCLE = re.compile(
    r"\{\{\s*<content_circle\b(.*?)/>\s*\}\}",
    re.IGNORECASE,
)
CIRCLE_GRID = re.compile(
    r"\{%\s*</?circle_grid\b[^%]*%\}",
    re.IGNORECASE,
)
CODE_BLOCK = re.compile(r"(^```.*?^```[ \t]*$)", re.M | re.S)
HTML_LINK = re.compile(r'<a\b[^>]*?href="([^"]+)"[^>]*>(.*?)</a>', re.I | re.S)
MARKDOWN_LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
# A URL in the text, but not one that already has its footnote (a link whose text is its URL).
BARE_URL = re.compile(r"(?<![(\[])(https?://[^\s<>\"\[\]]++)(?!\[\^)")
MARKDOWN_IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
HTML_TAG = re.compile(r"</?(?:ol|ul|li|p|div|span)[^>]*>", re.IGNORECASE)
# Block components of practice pages (templates/components.html): {% <name args> %} ... {% </name> %},
# {{ <stage ... /> }} for a stage without text. The book expands them to the HTML they render.
BLOCK_OPEN = re.compile(r"\{%\s*<(panel|example|stages|stage|steps|elements|element|options|option|gallery|value_grid)\b(.*?)>\s*%\}")
BLOCK_CLOSE = re.compile(r"\{%\s*</(panel|example|stages|stage|steps|elements|element|options|option|gallery|value_grid)>\s*%\}")
VALUE_CARD = re.compile(r"\{\{\s*<value_card\b(.*?)/>\s*\}\}")
STAGE_SELF = re.compile(r"\{\{\s*<stage\b(.*?)/>\s*\}\}")
BLOCK_ARG = re.compile(r"(\w+)(?:=(?:\"([^\"]*)\"|`([^`]*)`|'([^']*)'|\{([^}]*)\}))?")
FRONTMATTER = re.compile(r"^(?:---|\+\+\+)\r?\n.*?\r?\n(?:---|\+\+\+)\r?\n", re.DOTALL)


def parse_frontmatter(text: str) -> dict[str, Any]:
    match = re.match(r"^(?:---|\+\+\+)\r?\n(.*?)\r?\n(?:---|\+\+\+)\r?\n", text, re.DOTALL)
    if not match:
        return {}

    raw = match.group(1)
    if text.startswith("---") and yaml is not None:
        return yaml.safe_load(raw) or {}

    data: dict[str, Any] = {}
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


def block_args(raw: str) -> dict[str, str]:
    args = {}
    for m in BLOCK_ARG.finditer(raw):
        values = [v for v in m.groups()[1:] if v is not None]
        args[m.group(1)] = values[0] if values else ""
    return args


HTML_IMG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
HTML_ATTR = re.compile(r'(\w+)="([^"]*)"')


def _md_image(src: str, alt: str, size: str) -> str:
    """A Markdown image; with alt text it becomes a figure with that caption, without it an inline picture."""
    alt = alt.replace("[", "(").replace("]", ")")
    return f"![{alt}]({src}){{{size}}}"


IN_PRACTICE = re.compile(r"^## In practice[^\n]*\n.*?(?=^## |\Z)", re.MULTILINE | re.DOTALL)
MD_IMAGE_ANY = re.compile(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?")


def expand_blocks(body: str, extra: dict[str, Any]) -> str:
    """Write the block components of a page (templates/components.html) and <img> tags as Markdown for the book.

    The "In practice" section keeps its text but loses its pictures, to keep the book short."""
    parts, last = [], 0
    for m in IN_PRACTICE.finditer(body):
        parts += [_expand(body[last:m.start()], extra, True), _expand(m.group(0), extra, False)]
        last = m.end()
    parts.append(_expand(body[last:], extra, True))
    return "".join(parts)


def _expand(body: str, extra: dict[str, Any], images: bool) -> str:
    def md_image(src: str, alt: str, size: str) -> str:
        return _md_image(src, alt, size) if images else ""

    def opening(name: str, args: dict[str, str]) -> str:
        if name == "panel":
            return md_image(extra.get("icon", ""), extra.get("jumbotronAlt", ""), "width=60%") + "\n\n"
        if name == "example":
            size = "width=80%" if args.get("wide") == "true" else "width=60%"
            return md_image(args.get("img", ""), args.get("alt", ""), size) + "\n\n"
        if name == "stage":
            # A small picture with the label beside it, the text on the next line.
            return md_image(args.get("img", ""), "", "width=12%") + f" **{args.get('label', '')}**\\"
        if name == "element":
            return (f"#### {args.get('title', '')}\n\n" + md_image(args.get("img", ""), "", "width=20%")
                    + f"\n\n*{args.get('position', '')}*\n\n")
        if name == "option" and args.get("img"):
            return md_image(args["img"], args.get("alt", ""), "width=50%") + "\n\n"
        return ""

    def html_img(match: re.Match[str]) -> str:
        attrs = dict(HTML_ATTR.findall(match.group(0)))
        if not attrs.get("src"):
            return ""
        return "\n\n" + md_image(attrs["src"], html.unescape(attrs.get("alt", "")), "width=60%") + "\n\n"

    def value_card(match: re.Match[str]) -> str:
        args = block_args(match.group(1))
        return md_image(args.get("img", ""), "", "width=12%") + f" **{args.get('title', '')}**\\\n{args.get('text', '')}"

    text = VALUE_CARD.sub(value_card, body)
    text = STAGE_SELF.sub(lambda m: opening("stage", block_args(m.group(1))).rstrip("\\") + "\n\n", text)
    text = BLOCK_OPEN.sub(lambda m: opening(m.group(1), block_args(m.group(2))), text)
    text = BLOCK_CLOSE.sub("", text)
    text = HTML_IMG.sub(html_img, text)
    return text if images else MD_IMAGE_ANY.sub("", text)


def body_without_frontmatter(text: str) -> str:
    return FRONTMATTER.sub("", text, count=1).strip()


def slugify_anchor(prefix: str, slug: str) -> str:
    return f"{prefix}-{slug}"


def normalize_url(url: str) -> str:
    url = url.strip().strip('"')
    if ' "' in url:
        url = url.split(' "')[0].strip()
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        return url.strip()
    netloc = parsed.netloc.lower()
    path = parsed.path.rstrip("/") or ""
    # Drop fragment; keep query for distinct resources
    return urlunparse((parsed.scheme.lower(), netloc, path, parsed.params, parsed.query, ""))


def typst_safe_url(url: str) -> str:
    """Encode characters that Typst treats as syntax in URL strings."""
    return url.replace("@", "%40").replace("#", "%23")


@dataclass
class ReferenceRegistry:
    """Assigns stable numeric ids to external URLs."""

    _url_to_id: dict[str, int] = field(default_factory=dict)
    _id_to_url: dict[int, str] = field(default_factory=dict)
    _next_id: int = 1

    def register(self, url: str) -> int:
        normalized = normalize_url(url)
        if normalized in self._url_to_id:
            return self._url_to_id[normalized]
        ref_id = self._next_id
        self._next_id += 1
        self._url_to_id[normalized] = ref_id
        self._id_to_url[ref_id] = normalized
        return ref_id

    def ref_mark(self, ref_id: int) -> str:
        return f"[^{ref_id}]"

    def to_json(self) -> list[dict[str, Any]]:
        return [
            {"id": ref_id, "url": url}
            for ref_id, url in sorted(self._id_to_url.items())
        ]


@dataclass
class SlugIndex:
    practices: dict[str, dict[str, str]] = field(default_factory=dict)
    blogs: dict[str, dict[str, str]] = field(default_factory=dict)

    def practice_anchor(self, slug: str) -> str | None:
        entry = self.practices.get(slug)
        return f"#practice-{slug}" if entry else None

    def practice_title(self, slug: str) -> str:
        entry = self.practices.get(slug)
        return entry["title"] if entry else slug.replace("-", " ").title()

    def blog_anchor(self, slug: str) -> str | None:
        entry = self.blogs.get(slug)
        return f"#blog-{slug}" if entry else None

    def blog_title(self, slug: str) -> str:
        entry = self.blogs.get(slug)
        return entry["title"] if entry else slug.replace("-", " ").title()


class BookExporter:
    def __init__(self) -> None:
        if yaml is None:
            raise SystemExit("PyYAML is required. Run: uv sync")

        self.config = self._load_config()
        self.registry = ReferenceRegistry()
        self.slug_index = SlugIndex()
        self.author_cache: dict[str, str] = {}
        self.manifest: list[dict[str, Any]] = []
        self.copied_images: set[str] = set()

    def _load_config(self) -> dict[str, Any]:
        path = BOOK_DIR / "metadata.yaml"
        with path.open(encoding="utf-8") as handle:
            return yaml.safe_load(handle) or {}

    def _resolve_author(self, slug: str) -> str:
        if slug in self.author_cache:
            return self.author_cache[slug]
        path = AUTHORS_DIR / f"{slug.lower()}.json"
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            name = data.get("title") or slug
        else:
            name = slug
        self.author_cache[slug] = name
        return name

    def _resolve_authors(self, extra: dict[str, Any]) -> list[str]:
        authors = extra.get("authors") or []
        return [self._resolve_author(str(a)) for a in authors if a]

    def _is_english(self, fm: dict[str, Any]) -> bool:
        lang = fm.get("lang", "en")
        return lang in ("en", None, "")

    def _build_slug_index(self) -> None:
        for path in sorted(PRACTICE_DIR.glob("*.md")):
            if path.name.startswith("_"):
                continue
            fm = parse_frontmatter(path.read_text(encoding="utf-8"))
            if not self._is_english(fm):
                continue
            slug = path.stem
            extra = fm.get("extra") or {}
            self.slug_index.practices[slug] = {
                "title": fm.get("title") or slug,
                "mobiusTag": (extra.get("mobiusTag") or "foundation").lower(),
            }

        for path in sorted(BLOG_DIR.glob("*.md")):
            if path.name.startswith("_"):
                continue
            fm = parse_frontmatter(path.read_text(encoding="utf-8"))
            if not self._is_english(fm):
                continue
            slug = path.stem
            self.slug_index.blogs[slug] = {
                "title": fm.get("title") or slug,
                "date": fm.get("date") or "",
            }

    def _internal_path(self, href: str) -> tuple[str, str] | None:
        """Return (kind, slug) for internal OPL paths."""
        href = href.strip()
        for prefix in ("https://openpracticelibrary.com", "http://openpracticelibrary.com"):
            if href.startswith(prefix):
                href = href[len(prefix) :] or "/"

        for prefix in ("/practice/", "/blog/"):
            if href.startswith(prefix):
                rest = href[len(prefix) :].strip("/")
                slug = rest.split("/")[0].split("#")[0].split("?")[0]
                if slug:
                    kind = "practice" if prefix == "/practice/" else "blog"
                    return kind, slug
        return None

    def _transform_youtube(self, match: re.Match[str]) -> str:
        video_id = match.group(1)
        url = f"https://www.youtube.com/watch?v={video_id}"
        ref_id = self.registry.register(url)
        title = html.unescape(match.group(2) or "")
        label = title if title else "Watch video"
        return f"{label}{self.registry.ref_mark(ref_id)}"

    def _transform_vimeo(self, match: re.Match[str]) -> str:
        url = f"https://vimeo.com/{match.group(1)}"
        ref_id = self.registry.register(url)
        title = html.unescape(match.group(2) or "")
        return f"{title or 'Watch video'}{self.registry.ref_mark(ref_id)}"

    def _transform_podcast(self, match: re.Match[str]) -> str:
        args = self._parse_component_args(match.group(1))
        url = args.get("url", "")
        if not url:
            return ""
        ref_id = self.registry.register(url)
        label = args.get("title") or "Listen to the episode"
        if args.get("show"):
            label = f"{label} ({args['show']})"
        return f"{label}{self.registry.ref_mark(ref_id)}"

    def _parse_component_args(self, raw: str) -> dict[str, str]:
        return {k: html.unescape(v) for k, v in re.findall(r'(\w+)="([^"]*)"', raw)}

    def _transform_content_circle(self, match: re.Match[str]) -> str:
        args = self._parse_component_args(match.group(1))
        parts: list[str] = []
        if args.get("title"):
            parts.append(f"### {args['title']}")
        if args.get("stat"):
            stat_line = args["stat"]
            if args.get("label"):
                stat_line = f"{stat_line} — {args['label']}"
            parts.append(stat_line)
        if args.get("text"):
            parts.append(args["text"])
        if args.get("img"):
            parts.append(f"![]({args['img']})")
        return "\n\n".join(parts) if parts else ""

    def _transform_link(self, match: re.Match[str]) -> str:
        text, href = match.group(1), match.group(2).strip()
        if ' "' in href:
            href = href.split(' "')[0].strip()
        if href.startswith("#") or href.startswith("mailto:"):
            return match.group(0)

        internal = self._internal_path(href)
        if internal:
            kind, slug = internal
            if kind == "practice":
                anchor = self.slug_index.practice_anchor(slug)
                if anchor:
                    link_text = text or self.slug_index.practice_title(slug)
                    return f"[{link_text}]({anchor})"
            if kind == "blog":
                anchor = self.slug_index.blog_anchor(slug)
                if anchor:
                    link_text = text or self.slug_index.blog_title(slug)
                    return f"[{link_text}]({anchor})"

        if href.startswith("/"):
            ref_id = self.registry.register(f"https://openpracticelibrary.com{href}")
            link_text = text or href
            return f"{link_text}{self.registry.ref_mark(ref_id)}"

        if href.startswith("http://") or href.startswith("https://"):
            ref_id = self.registry.register(href)
            link_text = text or href
            return f"{link_text}{self.registry.ref_mark(ref_id)}"

        return match.group(0)

    def _transform_bare_url(self, match: re.Match[str]) -> str:
        url = match.group(1).rstrip(".,;:)")
        trailing = match.group(0)[len(url) :]
        ref_id = self.registry.register(url)
        return f"{self.registry.ref_mark(ref_id)}{trailing}"

    @staticmethod
    def _detect_image_suffix(path: Path) -> str | None:
        header = path.read_bytes()[:32]
        if header.startswith(b"\x89PNG\r\n\x1a\n"):
            return ".png"
        if header.startswith(b"\xff\xd8\xff"):
            return ".jpg"
        if header.startswith(b"GIF87a") or header.startswith(b"GIF89a"):
            return ".gif"
        if header.startswith(b"RIFF") and header[8:12] == b"WEBP":
            return ".webp"
        if header.lstrip().startswith(b"<") and b"<svg" in header.lower():
            return ".svg"
        return None

    def _normalize_image_copy(self, src: Path, filename: str) -> str:
        """Copy image to assets, normalizing format for PDF/EPUB engines."""
        actual_suffix = self._detect_image_suffix(src) or src.suffix.lower()
        stem = Path(filename).stem
        dest = IMAGES_OUT / filename

        if actual_suffix != Path(filename).suffix.lower():
            dest = IMAGES_OUT / (stem + actual_suffix)

        if str(dest) in self.copied_images:
            return dest.name

        dest.parent.mkdir(parents=True, exist_ok=True)

        if actual_suffix in (".webp",):
            from PIL import Image

            png_dest = IMAGES_OUT / f"{stem}.png"
            with Image.open(src) as img:
                if img.mode in ("RGBA", "LA", "P"):
                    img.save(png_dest, format="PNG")
                else:
                    img.convert("RGB").save(png_dest, format="PNG")
            self.copied_images.add(str(png_dest))
            return png_dest.name

        shutil.copy2(src, dest)
        self.copied_images.add(str(dest))
        return dest.name

    def _copy_image(self, src_path: str) -> str:
        """Copy image to assets and return relative path from manuscript file."""
        if src_path.startswith("http://") or src_path.startswith("https://"):
            ref_id = self.registry.register(src_path)
            return self.registry.ref_mark(ref_id)

        rel = src_path.lstrip("/")
        if rel.startswith("images/"):
            filename = rel[len("images/") :]
        else:
            filename = Path(rel).name

        src = IMAGES_SRC / filename if rel.startswith("images/") else ROOT / "static" / rel
        if not src.exists() and src_path.startswith("/"):
            src = ROOT / "static" / src_path.lstrip("/")

        if src.exists():
            actual_suffix = self._detect_image_suffix(src)
            if actual_suffix is None:
                return ""
            output_name = self._normalize_image_copy(src, filename)
            return f"../assets/images/{output_name}"

        return src_path

    def _transform_image(self, match: re.Match[str]) -> str:
        alt, src = match.group(1), match.group(2).strip()
        new_src = self._copy_image(src)
        if not new_src:
            return alt or ""
        return f"![{alt}]({new_src})"

    def _strip_html_blocks(self, text: str) -> str:
        return HTML_TAG.sub("", text)

    def _transform_body(self, body: str) -> str:
        # Code blocks keep their text as written: links in them are not turned into footnotes.
        parts = CODE_BLOCK.split(body)
        text = "".join(part if i % 2 else self._transform_prose(part) for i, part in enumerate(parts))
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

    def _transform_prose(self, text: str) -> str:
        text = YOUTUBE_COMPONENT.sub(self._transform_youtube, text)
        text = VIMEO_COMPONENT.sub(self._transform_vimeo, text)
        text = PODCAST_COMPONENT.sub(self._transform_podcast, text)
        text = CIRCLE_GRID.sub("", text)
        text = CONTENT_CIRCLE.sub(self._transform_content_circle, text)
        text = MARKDOWN_IMAGE.sub(self._transform_image, text)
        # HTML links (picture credits, lists written in HTML) as Markdown links, so they get a footnote too.
        text = HTML_LINK.sub(lambda m: f"[{m.group(2)}]({html.unescape(m.group(1))})", text)
        text = MARKDOWN_LINK.sub(self._transform_link, text)
        text = BARE_URL.sub(self._transform_bare_url, text)
        text = self._strip_html_blocks(text)
        # Prevent "text[^85]:" in body from being parsed as a footnote definition.
        return re.sub(r"(\[\^\d+\]):", r"\1\\:", text)

    def _book_header(
        self,
        fm: dict[str, Any],
        source: Path,
        *,
        mobius: str | None = None,
        kind: str = "page",
    ) -> str:
        extra = fm.get("extra") or {}
        lines = ["---"]
        lines.append(f"title: {json.dumps(fm.get('title') or source.stem)}")
        if extra.get("subtitle"):
            lines.append(f"subtitle: {json.dumps(extra['subtitle'])}")
        authors = self._resolve_authors(extra)
        if authors:
            lines.append("authors:")
            for author in authors:
                lines.append(f"  - {json.dumps(author)}")
        if mobius:
            lines.append(f"mobius: {mobius}")
        lines.append(f"kind: {kind}")
        lines.append(f"source: {json.dumps(str(source.relative_to(ROOT)))}")
        if fm.get("date"):
            lines.append(f"date: {json.dumps(str(fm['date']))}")
        lines.append("---")
        return "\n".join(lines)

    def _write_chapter(
        self,
        out_path: Path,
        fm: dict[str, Any],
        source: Path,
        body: str,
        *,
        mobius: str | None = None,
        kind: str = "page",
        anchor: str | None = None,
        heading_level: int = 1,
    ) -> None:
        transformed = self._transform_body(expand_blocks(body, fm.get("extra") or {}))
        header = self._book_header(fm, source, mobius=mobius, kind=kind)
        title = fm.get("title") or source.stem
        # A heading at the very start of the body repeats the title in other words: the Mobius texts start
        # with "# Foundation" or "# The Mobius Loop". The chapter title takes its place.
        transformed = re.sub(rf"\A\s*(?:#[ \t]+[^\n]*|#+[ \t]+{re.escape(str(title))}[ \t]*)\n", "", transformed)
        hashes = "#" * heading_level
        anchor_suffix = f" {{#{anchor}}}" if anchor else ""
        if kind == "section-intro":
            # The part heading ("Part: Foundation") already names this text.
            content = f"{header}\n\n{transformed.lstrip()}\n"
        else:
            content = f"{header}\n\n{hashes} {title}{anchor_suffix}\n\n{transformed}\n"

        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")

        entry: dict[str, Any] = {
            "file": str(out_path.relative_to(MANUSCRIPT)),
            "title": title,
            "kind": kind,
            "source": str(source.relative_to(ROOT)),
        }
        if mobius:
            entry["mobius"] = mobius
        if anchor:
            entry["anchor"] = anchor
        self.manifest.append(entry)

    def _export_front_matter(self) -> None:
        section = MANUSCRIPT / "00-front-matter"
        sources = [
            (CONTENT / "about.md", "about.md"),
            (MOBIUS_DIR / "mobius.md", "mobius-overview.md"),
            (MOBIUS_DIR / "license.md", "license.md"),
        ]
        for src, name in sources:
            if not src.exists():
                continue
            text = src.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            if not self._is_english(fm):
                continue
            body = body_without_frontmatter(text)
            self._write_chapter(section / name, fm, src, body, kind="front-matter")

    def _export_mobius_part(self, mobius_key: str, section_dir: Path) -> None:
        intro_path = MOBIUS_DIR / f"{mobius_key}.md"
        if intro_path.exists():
            text = intro_path.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            body = body_without_frontmatter(text)
            self._write_chapter(
                section_dir / "_intro.md",
                fm,
                intro_path,
                body,
                mobius=mobius_key,
                kind="section-intro",
            )

        practices = [
            (slug, data)
            for slug, data in self.slug_index.practices.items()
            if data["mobiusTag"] == mobius_key
        ]
        practices.sort(key=lambda item: item[1]["title"].lower())

        for slug, _data in practices:
            path = PRACTICE_DIR / f"{slug}.md"
            text = path.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            body = body_without_frontmatter(text)
            self._write_chapter(
                section_dir / f"{slug}.md",
                fm,
                path,
                body,
                mobius=mobius_key,
                kind="practice",
                anchor=f"practice-{slug}",
            )

    def _export_mobius_parts(self) -> None:
        part_dirs = {
            "foundation": MANUSCRIPT / "01-foundation",
            "discovery": MANUSCRIPT / "02-discovery",
            "options": MANUSCRIPT / "03-options",
            "delivery": MANUSCRIPT / "04-delivery",
        }
        for mobius_key in self.config.get("mobius_order", list(part_dirs.keys())):
            if mobius_key in part_dirs:
                self._export_mobius_part(mobius_key, part_dirs[mobius_key])

    def _export_editorial(self) -> None:
        section = MANUSCRIPT / "05-editorial"
        for name in self.config.get("editorial_pages", []):
            src = PAGE_DIR / name
            if not src.exists():
                continue
            text = src.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            if not self._is_english(fm):
                continue
            body = body_without_frontmatter(text)
            self._write_chapter(section / name, fm, src, body, kind="editorial")

    def _export_blog(self) -> None:
        section = MANUSCRIPT / "06-blog"
        posts: list[tuple[str, str, Path]] = []
        for path in sorted(BLOG_DIR.glob("*.md")):
            if path.name.startswith("_"):
                continue
            fm = parse_frontmatter(path.read_text(encoding="utf-8"))
            if not self._is_english(fm):
                continue
            posts.append((str(fm.get("date") or ""), fm.get("title") or path.stem, path))
        posts.sort(key=lambda item: item[0])

        for _date, _title, path in posts:
            text = path.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            body = body_without_frontmatter(text)
            slug = path.stem
            self._write_chapter(
                section / f"{slug}.md",
                fm,
                path,
                body,
                kind="blog",
                anchor=f"blog-{slug}",
            )

    def _generate_qr_codes(self) -> None:
        if qrcode is None:
            print("Warning: qrcode not installed; skipping QR PNG generation. Run: uv sync")
            return

        QR_OUT.mkdir(parents=True, exist_ok=True)
        factory = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=2,
        )
        for ref_id, url in sorted(
            ((entry["id"], entry["url"]) for entry in self.registry.to_json()),
            key=lambda item: item[0],
        ):
            factory.clear()
            factory.add_data(url)
            factory.make(fit=True)
            img = factory.make_image(fill_color="black", back_color="white")
            img.save(QR_OUT / f"{ref_id}.png")

    def _write_appendix(self) -> None:
        lines = [
            "---",
            'title: "URL Reference Index"',
            "kind: appendix",
            "---",
            "",
            "# URL Reference Index",
            "",
            "Scan a QR code to open the linked website.",
            "",
        ]
        # Fifteen QR codes per page in the PDF, three across and five down; rows of three in the EPUB.
        entries = self.registry.to_json()
        per_page = 15
        for start in range(0, len(entries), per_page):
            page = entries[start : start + per_page]
            cells = []
            for entry in page:
                # Zero-width spaces let a long URL wrap after its separators. A very long one is cut short
                # to fit three lines: the QR code holds all of it, and so does the footnote in the text.
                url = entry["url"] if len(entry["url"]) <= 100 else entry["url"][:99] + "…"
                shown = re.sub(r"([/.?&=_-])", "\\1\u200b", url).replace("\\", "\\\\").replace('"', '\\"')
                cells.append(
                    f'block(breakable: false, width: 100%, height: 1.5in)[#set par(leading: 0.4em, spacing: 0.3em);'
                    f' #align(center)[#image("../assets/qr/{entry["id"]}.png", width: 0.95in)'
                    f' #text(size: 9pt, weight: "bold")[{entry["id"]}] \\ #text(size: 6.5pt, fill: luma(90), "{shown}")]]'
                )
            if start:
                lines.extend(["```{=typst}", "#pagebreak()", "```", ""])
            lines.extend(
                [
                    "```{=typst}",
                    "#grid(columns: (1fr, 1fr, 1fr), column-gutter: 14pt, row-gutter: 8pt,",
                    *[f"  {cell}," for cell in cells],
                    ")",
                    "```",
                    "",
                    "<!-- epub -->",
                    "",
                    "|   |   |   |",
                    "|:-:|:-:|:-:|",
                    *[
                        "| " + " | ".join(
                            f'![QR code for reference {e["id"]}](../assets/qr/{e["id"]}.png){{width=100%}}<br>**{e["id"]}** {e["url"]}'
                            for e in page[row : row + 3]
                        ) + " |" * (1 + 3 - len(page[row : row + 3]))
                        for row in range(0, len(page), 3)
                    ],
                    "",
                    "<!-- /epub -->",
                    "",
                ]
            )

        appendix_path = MANUSCRIPT / "appendix-url-index.md"
        appendix_path.write_text("\n".join(lines), encoding="utf-8")
        self.manifest.append(
            {
                "file": str(appendix_path.relative_to(MANUSCRIPT)),
                "title": "URL Reference Index",
                "kind": "appendix",
            }
        )

    def _write_book_concat(self) -> None:
        """Concatenate all manuscript files into BOOK.md for future Pandoc use."""
        # The title and subtitle are on the cover (book/templates/book.typ) and the EPUB title page,
        # from book/publish.yaml, so the book starts with its first chapter.
        book_parts: list[str] = []
        book_meta = self.config

        ordered_dirs = [
            "00-front-matter",
            "01-foundation",
            "02-discovery",
            "03-options",
            "04-delivery",
            "05-editorial",
            "06-blog",
        ]
        mobius_labels = book_meta.get("mobius_labels", {})
        # Every section starts with a title page (book/templates/book.typ shows a heading with a
        # "section-" label as one): the four parts of the loop, and these.
        section_names = {"00-front-matter": "Introduction", "05-editorial": "Contributing", "06-blog": "Blog"}
        # In the PDF, the page after a section's title page lists its chapters.
        section_contents = "```{=typst}\n#section-contents()\n```\n"

        for dir_name in ordered_dirs:
            section_path = MANUSCRIPT / dir_name
            if not section_path.exists():
                continue

            if dir_name in section_names:
                name = section_names[dir_name]
                book_parts.append(f"\n# {name} {{#section-{dir_name.split('-', 1)[1]}}}\n")
            else:
                mobius_key = dir_name.split("-", 1)[1]
                label = mobius_labels.get(mobius_key, mobius_key.title())
                book_parts.append(f"\n# Part: {label} {{#section-{mobius_key}}}\n")

            files = sorted(section_path.glob("*.md"), key=lambda p: (p.name != "_intro.md", p.name))
            for i, md_file in enumerate(files):
                if i == 0 and md_file.name != "_intro.md" or i == 1 and files[0].name == "_intro.md":
                    book_parts.append(section_contents)
                text = md_file.read_text(encoding="utf-8")
                # Drop YAML front matter from concatenated output
                text = FRONTMATTER.sub("", text, count=1).strip()
                book_parts.append(text)
                book_parts.append("")

        appendix = MANUSCRIPT / "appendix-url-index.md"
        if appendix.exists():
            text = FRONTMATTER.sub("", appendix.read_text(encoding="utf-8"), count=1).strip()
            # One chapter only, so no contents page of its own.
            book_parts.append("\n# References {#section-references}\n")
            book_parts.append(text)

        book_body = "\n\n".join(book_parts).strip() + "\n"
        (MANUSCRIPT / "BOOK.md").write_text(book_body, encoding="utf-8")
        self._write_book_publish(book_body)

    def _footnote_definitions(self) -> str:
        lines = ["", "<!-- Pandoc footnote definitions -->", ""]
        for entry in self.registry.to_json():
            ref_id = entry["id"]
            url = typst_safe_url(entry["url"])
            lines.append(f"[^{ref_id}]: <{url}>")
        return "\n".join(lines) + "\n"

    def _typst_safe_urls_in_text(self, text: str) -> str:
        def repl(match: re.Match[str]) -> str:
            return typst_safe_url(match.group(0))

        return re.sub(r"https?://[^\s<>\"]+", repl, text)

    def _write_book_publish(self, book_body: str) -> None:
        """Write Pandoc-ready manuscript with asset paths and footnote definitions."""
        publish_body = book_body.replace("../assets/", "assets/")
        publish_body = self._typst_safe_urls_in_text(publish_body)
        # Typst treats @word as citations; URLs already encode @ as %40.
        publish_body = re.sub(r"(?<!%)@", r"\\@", publish_body)
        publish_body += self._footnote_definitions()
        # The QR appendix has a Typst grid for the PDF and a table of images for the EPUB.
        epub_only = re.compile(r"<!-- epub -->\n.*?<!-- /epub -->\n", re.S)
        typst_only = re.compile(r"```\{=typst\}\n.*?```\n", re.S)
        (MANUSCRIPT / "BOOK-publish.md").write_text(epub_only.sub("", publish_body), encoding="utf-8")
        epub_body = typst_only.sub("", publish_body).replace("<!-- epub -->\n", "").replace("<!-- /epub -->\n", "")
        (MANUSCRIPT / "BOOK-epub.md").write_text(epub_body, encoding="utf-8")

    def _clean_output(self) -> None:
        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)
        MANUSCRIPT.mkdir(parents=True, exist_ok=True)
        IMAGES_OUT.mkdir(parents=True, exist_ok=True)
        QR_OUT.mkdir(parents=True, exist_ok=True)

    def _write_cover_images(self) -> None:
        """The site's logo and loop as PNG for the cover (Typst cannot read WebP)."""
        from PIL import Image

        cover = ASSETS / "cover"
        cover.mkdir(parents=True, exist_ok=True)
        for name in ("opl-logo", "loop"):
            with Image.open(IMAGES_SRC / f"{name}.webp") as img:
                img.save(cover / f"{name}.png", format="PNG")

    def run(self) -> None:
        self._clean_output()
        self._build_slug_index()
        self._export_front_matter()
        self._export_mobius_parts()
        self._export_editorial()
        self._export_blog()
        self._generate_qr_codes()
        self._write_appendix()
        self._write_book_concat()
        self._write_cover_images()

        references_path = OUTPUT / "references.json"
        references_path.write_text(
            json.dumps({"references": self.registry.to_json()}, indent=2),
            encoding="utf-8",
        )

        manifest_path = OUTPUT / "manifest.json"
        manifest_path.write_text(
            json.dumps(
                {
                    "title": self.config.get("title"),
                    "version": self.config.get("version"),
                    "chapters": self.manifest,
                    "practice_count": sum(1 for c in self.manifest if c.get("kind") == "practice"),
                    "blog_count": sum(1 for c in self.manifest if c.get("kind") == "blog"),
                    "reference_count": len(self.registry.to_json()),
                },
                indent=2,
            ),
            encoding="utf-8",
        )

        print(f"Wrote manuscript to {MANUSCRIPT}")
        print(f"  Practices: {sum(1 for c in self.manifest if c.get('kind') == 'practice')}")
        print(f"  Blog posts: {sum(1 for c in self.manifest if c.get('kind') == 'blog')}")
        print(f"  External references: {len(self.registry.to_json())}")
        print(f"  Images copied: {len(self.copied_images)}")


def main() -> None:
    BookExporter().run()


if __name__ == "__main__":
    main()
