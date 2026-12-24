#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# shellcheck source=ensure-zola.sh
source "$(dirname "$0")/ensure-zola.sh"

if python3 -c "import yaml" 2>/dev/null; then
  python3 scripts/generate-search-index.py
else
  uv run python scripts/generate-search-index.py
fi
# Lists translations that are older than their English page; it only reports.
python3 scripts/check-translations.py || true
rm -rf authors i18n practice_areas.toml
cp -r data/authors authors
cp -r data/i18n i18n
cp data/practice_areas.toml practice_areas.toml

# static/css/main.css is in git, so without npm the site can still be built with SKIP_CSS=1.
# Only a change in styles/ or new Tailwind classes need the CSS to be built again.
if [ "${SKIP_CSS:-}" != 1 ]; then
  [ -d node_modules ] || npm ci
  npm run build:css
fi

# ZOLA_BASE_URL overrides config.toml's base_url, e.g. for a local Docker image.
"$ZOLA" build ${ZOLA_BASE_URL:+--base-url "$ZOLA_BASE_URL"}
