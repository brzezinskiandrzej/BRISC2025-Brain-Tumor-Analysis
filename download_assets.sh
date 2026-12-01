#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
exec "${PYTHON:-python}" scripts/download_assets.py "${1:-demo}" "${@:2}"
