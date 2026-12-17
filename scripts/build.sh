#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# shellcheck source=ensure-zola.sh
source "$(dirname "$0")/ensure-zola.sh"

if [ ! -d node_modules ]; then
  npm install
fi

if command -v uv >/dev/null 2>&1; then
  uv run python scripts/generate-search-index.py
else
  python3 scripts/generate-search-index.py
fi
rm -rf authors i18n practice_areas.toml
cp -r data/authors authors
cp -r data/i18n i18n
cp data/practice_areas.toml practice_areas.toml
npm run build:css
# ZOLA_BASE_URL overrides config.toml's base_url, e.g. for a local Docker image.
"$ZOLA" build ${ZOLA_BASE_URL:+--base-url "$ZOLA_BASE_URL"}
