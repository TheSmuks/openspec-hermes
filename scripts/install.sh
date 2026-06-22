#!/usr/bin/env bash
set -euo pipefail

REPO="${OPENSPEC_HERMES_REPO:-TheSmuks/openspec-hermes}"
REF="${OPENSPEC_HERMES_REF:-main}"
WITH_OPENSPEC="${WITH_OPENSPEC:-1}"
BOOTSTRAP_PROJECT="${BOOTSTRAP_PROJECT:-}"
FORCE="${FORCE:-0}"

if ! command -v python >/dev/null 2>&1; then
  if command -v python3 >/dev/null 2>&1; then
    PYTHON=python3
  else
    echo "python or python3 is required" >&2
    exit 1
  fi
else
  PYTHON=python
fi

TMPDIR="$(mktemp -d)"
cleanup() { rm -rf "$TMPDIR"; }
trap cleanup EXIT

ARCHIVE_URL="https://github.com/${REPO}/archive/${REF}.tar.gz"
echo "Downloading ${ARCHIVE_URL}"

if command -v curl >/dev/null 2>&1; then
  curl -fsSL "$ARCHIVE_URL" -o "$TMPDIR/openspec-hermes.tar.gz"
elif command -v wget >/dev/null 2>&1; then
  wget -qO "$TMPDIR/openspec-hermes.tar.gz" "$ARCHIVE_URL"
else
  echo "curl or wget is required" >&2
  exit 1
fi

tar -xzf "$TMPDIR/openspec-hermes.tar.gz" -C "$TMPDIR"
SRC="$(find "$TMPDIR" -maxdepth 1 -type d -name 'openspec-hermes-*' | head -1)"

ARGS=()
if [ "$WITH_OPENSPEC" != "0" ]; then
  ARGS+=(--with-openspec)
fi
if [ -n "$BOOTSTRAP_PROJECT" ]; then
  ARGS+=(--bootstrap-project "$BOOTSTRAP_PROJECT")
fi
if [ "$FORCE" = "1" ]; then
  ARGS+=(--force)
fi

"$PYTHON" "$SRC/scripts/install.py" "${ARGS[@]}"
