#!/usr/bin/env bash
# Resolve Zola binary: use system install, or download to .bin/

ZOLA_VERSION="0.19.2"
ZOLA_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/.bin"
ZOLA_BIN="$ZOLA_DIR/zola"

if command -v zola >/dev/null 2>&1; then
  ZOLA="zola"
elif [ -x "$ZOLA_BIN" ]; then
  ZOLA="$ZOLA_BIN"
else
  mkdir -p "$ZOLA_DIR"
  ARCH="$(uname -m)"
  case "$ARCH" in
    x86_64) ZOLA_ARCH="x86_64-unknown-linux-gnu" ;;
    aarch64|arm64) ZOLA_ARCH="aarch64-unknown-linux-gnu" ;;
    *)
      echo "Unsupported architecture for automatic Zola install: $ARCH" >&2
      echo "Install Zola manually: https://www.getzola.org/documentation/getting-started/installation/" >&2
      exit 1
      ;;
  esac
  URL="https://github.com/getzola/zola/releases/download/v${ZOLA_VERSION}/zola-v${ZOLA_VERSION}-${ZOLA_ARCH}.tar.gz"
  echo "Downloading Zola v${ZOLA_VERSION} to ${ZOLA_BIN}..."
  curl -fsSL "$URL" | tar xz -C "$ZOLA_DIR"
  chmod +x "$ZOLA_BIN"
  ZOLA="$ZOLA_BIN"
fi

export ZOLA
