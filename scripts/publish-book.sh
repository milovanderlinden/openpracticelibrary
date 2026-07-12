#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

TARGET="${1:-all}"
FORCE=false

for arg in "$@"; do
  case "$arg" in
    --force) FORCE=true ;;
  esac
done

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "Error: $1 is required but not installed." >&2
    echo "  See book/README.md for installation instructions." >&2
    exit 1
  fi
}

require_cmd pandoc

MANUSCRIPT="book/output/manuscript/BOOK-publish.md"
if [[ ! -f "$MANUSCRIPT" ]] || [[ "$FORCE" == true ]]; then
  echo "Generating manuscript..."
  uv run python scripts/export-book.py
fi

if [[ ! -f "$MANUSCRIPT" ]]; then
  echo "Error: $MANUSCRIPT not found. Run: npm run export:book" >&2
  exit 1
fi

publish_epub() {
  echo "Building EPUB..."
  (
    cd book/output
    pandoc manuscript/BOOK-publish.md \
      --from markdown+footnotes \
      --metadata-file=../publish.yaml \
      --resource-path=. \
      --toc --toc-depth=3 \
      --split-level=1 \
      -o Open-Practice-Library.epub
  )
  echo "Wrote book/output/Open-Practice-Library.epub"
}

publish_pdf() {
  require_cmd typst
  echo "Building PDF..."
  (
    cd book/output
    pandoc manuscript/BOOK-publish.md \
      --from markdown+footnotes \
      --metadata-file=../publish.yaml \
      --resource-path=. \
      --pdf-engine=typst \
      --template=../templates/book.typ \
      --toc --toc-depth=3 \
      -o Open-Practice-Library.pdf
  )
  echo "Wrote book/output/Open-Practice-Library.pdf"
}

case "$TARGET" in
  epub)
    publish_epub
    ;;
  pdf)
    publish_pdf
    ;;
  all)
    publish_epub
    publish_pdf
    ;;
  *)
    echo "Usage: $0 [epub|pdf|all] [--force]" >&2
    exit 1
    ;;
esac
