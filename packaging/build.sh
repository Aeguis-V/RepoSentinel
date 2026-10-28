#!/usr/bin/env sh
set -eu

PYTHON="${PYTHON:-python3}"
OUTPUT="${OUTPUT:-dist}"

command -v "$PYTHON" >/dev/null 2>&1 || {
  echo "No Python runtime found. Install Python 3.10+ or set PYTHON to an existing interpreter." >&2
  exit 2
}

"$PYTHON" -c 'import importlib.util, sys; sys.exit(0 if importlib.util.find_spec("PyInstaller") else 1)' || {
  echo "PyInstaller is unavailable. This script does not install it automatically." >&2
  exit 2
}

mkdir -p "$OUTPUT"
"$PYTHON" -m PyInstaller --clean --noconfirm --onefile --name reposentinel src/reposentinel.py \
  --distpath "$OUTPUT" --workpath "$OUTPUT/build" --specpath "$OUTPUT/spec"
echo "Created $OUTPUT/reposentinel"

