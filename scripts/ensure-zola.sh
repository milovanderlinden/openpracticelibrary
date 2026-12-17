#!/usr/bin/env bash
# Resolve Zola binary: use a system or .bin/ install of the pinned version, or download it to .bin/

ZOLA_VERSION="0.23.6"
# From the release page, update together with the version
ZOLA_SHA256_x86_64="8f5132b3522412d04e395e0b25f6d68613ad272a873e54a2b3ebf664873024a4"
ZOLA_SHA256_aarch64="266448fffbf7c7004ca399d0e76dd699541771096d8a42aede98cebe2a029d02"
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
    x86_64) ZOLA_ARCH="x86_64-unknown-linux-gnu"; ZOLA_SHA256="$ZOLA_SHA256_x86_64" ;;
    aarch64|arm64) ZOLA_ARCH="aarch64-unknown-linux-gnu"; ZOLA_SHA256="$ZOLA_SHA256_aarch64" ;;
    *)
      echo "Unsupported architecture for automatic Zola install: $ARCH" >&2
      echo "Install Zola manually: https://www.getzola.org/documentation/getting-started/installation/" >&2
      exit 1
      ;;
  esac
  URL="${ZOLA_URL:-https://github.com/getzola/zola/releases/download/v${ZOLA_VERSION}/zola-v${ZOLA_VERSION}-${ZOLA_ARCH}.tar.gz}"
  echo "Downloading Zola v${ZOLA_VERSION} to ${ZOLA_BIN}..."
  curl -fsSL "$URL" -o "$ZOLA_DIR/zola.tar.gz"
  echo "$ZOLA_SHA256  $ZOLA_DIR/zola.tar.gz" | sha256sum -c - >/dev/null || { rm -f "$ZOLA_DIR/zola.tar.gz"; echo "Checksum of Zola does not match" >&2; exit 1; }
  tar xz -C "$ZOLA_DIR" -f "$ZOLA_DIR/zola.tar.gz"
  rm -f "$ZOLA_DIR/zola.tar.gz"
  chmod +x "$ZOLA_BIN"
  ZOLA="$ZOLA_BIN"
fi

export ZOLA
