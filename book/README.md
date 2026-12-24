# Open Practice Library — Book Manuscript Export

This folder holds configuration and documentation for exporting site content to a structured Markdown book manuscript, and publishing it as PDF or EPUB.

## Prerequisites

### Python (manuscript export)

Install [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

### Pandoc and Typst (PDF/EPUB publish)

| Tool | Purpose | Install |
|------|---------|---------|
| **Pandoc** 3.6.4 (≥ 3.0 works) | Markdown → EPUB/PDF | [pandoc.org/installing](https://pandoc.org/installing.html) |
| **Typst** 0.13.1 (newer versions lay out the template differently) | PDF engine for Pandoc | [github.com/typst/typst](https://github.com/typst/typst#installation) |

EPUB export requires Pandoc only. PDF export requires both Pandoc and Typst.

## Generate the manuscript

```bash
uv sync
npm run export:book
```

Or run the export script directly:

```bash
uv run python scripts/export-book.py
```

Output is written to `book/output/` (gitignored).

## Publish PDF and EPUB

Full pipeline (Markdown → EPUB + PDF):

```bash
npm run export:book:publish
```

Individual formats:

```bash
npm run export:book:epub   # EPUB only
npm run export:book:pdf    # PDF only (requires Typst)
```

Published files:

```
book/output/
  Open-Practice-Library.epub
  Open-Practice-Library.pdf
```

The publish script uses `book/output/manuscript/BOOK-publish.md` for the PDF and `BOOK-epub.md` for the EPUB: Pandoc-ready copies with corrected asset paths and footnote definitions. Re-run `npm run export:book` after content changes before publishing.

**On GitHub:** pushing a version tag (for example `git tag v1.2.0 && git push origin v1.2.0`) runs `.github/workflows/book.yml`. It builds both files with the Pandoc and Typst versions above, and DejaVu Sans as the font, and attaches them to the release of that tag, which it creates if there is none yet.

**Note:** The URL appendix includes ~979 QR code images. PDF builds may take several minutes and produce a large file (~200 MB).

**Image normalization:** During export, mislabeled file extensions (e.g. PNG saved as `.jpg`), WebP images, and non-image uploads are corrected or omitted so Pandoc/Typst can render PDF output reliably.

**Typst escaping:** The publish manuscript escapes `@` and URL characters that Typst treats as syntax (e.g. `@RISK`, Medium `@author` paths).

## Manuscript layout

```
book/output/
  manuscript/
    00-front-matter/     About, Mobius overview, license
    01-foundation/       Section intro + practices (mobiusTag: foundation)
    02-discovery/        Section intro + practices (mobiusTag: discovery)
    03-options/          Section intro + practices (mobiusTag: options)
    04-delivery/         Section intro + practices (mobiusTag: delivery)
    05-editorial/        Editorial and contribution guides
    06-blog/             Blog posts (chronological)
    appendix-url-index.md
    BOOK.md              Single-file concatenation (debugging)
    BOOK-publish.md      Pandoc input (asset paths + footnotes)
  assets/
    images/              Copied images referenced by the manuscript
    qr/                  QR code PNGs for external URLs
  references.json        URL registry (id → url)
  manifest.json          Chapter index with source paths
  Open-Practice-Library.epub
  Open-Practice-Library.pdf
```

## References and QR codes

- **External links** in practice/blog content become numbered references like `[^42]`.
- **Internal practice links** become in-book cross-references like `[Affinity Mapping](#practice-affinity-mapping)`.
- The **URL appendix** lists every external URL with a scannable QR code image.
- **Pandoc footnote definitions** at the end of `BOOK-publish.md` make references clickable in EPUB/PDF.

Readers can scan a QR code in a printed book to open the linked website.

## Configuration

| File | Purpose |
|------|---------|
| [`metadata.yaml`](metadata.yaml) | Book title, Mobius order, editorial pages |
| [`publish.yaml`](publish.yaml) | Pandoc metadata for EPUB/PDF |
| [`templates/book.typ`](templates/book.typ) | Typst template for PDF layout |
