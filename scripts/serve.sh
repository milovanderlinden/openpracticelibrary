#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# shellcheck source=ensure-zola.sh
source "$(dirname "$0")/ensure-zola.sh"

PORT="${1:-1111}"
exec "$ZOLA" serve --port "$PORT" --interface 127.0.0.1
