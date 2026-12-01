#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
mode="${1:-cuda}"
case "$mode" in cuda) variant=cu132 ;; cpu) variant=cpu ;; *) echo 'Użycie: bash setup.sh [cuda|cpu]' >&2; exit 2 ;; esac
py="${PYTHON:-python3.13}"
"$py" -c 'import sys; assert sys.version_info[:2]==(3,13), "Wymagany Python 3.13 (środowisko referencyjne 3.13.18)"'
"$py" -m venv .venv
.venv/bin/python -m pip install 'pip==26.3'
.venv/bin/python -m pip install "torch==2.15.0+$variant" "torchvision==0.29.2+$variant" --index-url "https://download.pytorch.org/whl/$variant"
.venv/bin/python -m pip install -c environment/constraints.txt -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python -m ipykernel install --prefix "$PWD/.venv" --name brisc2025 --display-name BRISC2025
.venv/bin/python scripts/check_environment.py --device "$mode"
echo 'Aktywuj: source .venv/bin/activate. Następnie pobierz artefakty i dataset według README.'
