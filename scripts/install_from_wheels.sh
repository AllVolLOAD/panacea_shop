#!/usr/bin/env bash
set -euo pipefail

WHEEL_DIR="${1:-./wheels}"

if [ ! -d "$WHEEL_DIR" ]; then
  echo "[install_from_wheels] Directory '$WHEEL_DIR' not found. Pass the path with wheels." >&2
  exit 1
fi

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Drop proxy variables to avoid pip trying corporate proxies when using local wheels
if [ -f "$SCRIPT_DIR/clear_proxy_env.sh" ]; then
  # shellcheck source=/dev/null
  source "$SCRIPT_DIR/clear_proxy_env.sh"
fi

python -m pip install --no-index --find-links "$WHEEL_DIR" -r "$PROJECT_ROOT/requirements.txt"
