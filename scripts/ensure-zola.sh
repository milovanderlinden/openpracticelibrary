#!/usr/bin/env bash
# Resolve Zola binary: use a system or .bin/ install of the pinned version, or download it to .bin/

ZOLA_VERSION="0.23.5"
ZOLA_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/.bin"
ZOLA_BIN="$ZOLA_DIR/zola"

zola_version_matches() {
  [ "$("$1" --version 2>/dev/null)" = "zola $ZOLA_VERSION" ]
}

if command -v zola >/dev/null 2>&1 && zola_version_matches zola; then
  ZOLA="zola"
elif [ -x "$ZOLA_BIN" ] && zola_version_matches "$ZOLA_BIN"; then
  ZOLA="$ZOLA_BIN"
else
  mkdir -p "$ZOLA_DIR"
  rm -f "$ZOLA_BIN"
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
