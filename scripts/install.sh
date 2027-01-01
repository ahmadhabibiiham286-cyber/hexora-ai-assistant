#!/usr/bin/env sh
set -eu

PYTHON="${PYTHON:-python3}"

if ! command -v "$PYTHON" >/dev/null 2>&1; then
    printf 'Python 3 tidak ditemukan. Pasang Python 3.10 atau lebih baru.\n' >&2
    exit 1
fi

"$PYTHON" -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install .
printf 'Hexora terpasang. Jalankan: .venv/bin/hexora\n'
