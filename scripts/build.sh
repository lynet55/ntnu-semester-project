#!/usr/bin/env bash
# Build main.pdf without losing comments made in a PDF viewer (see scripts/pdf_annots.py).
# Usage, from the project root: scripts/build.sh
set -u
cd "$(dirname "$0")/.."
PY=${PDF_ANNOTS_PY:-$HOME/.local/venvs/pdf-annots/bin/python}
[ -f main.pdf ] && "$PY" scripts/pdf_annots.py save main.pdf
latexmk -pdf -interaction=nonstopmode main.tex > /dev/null 2>&1; rc=$?
[ -f main.pdf ] && "$PY" scripts/pdf_annots.py restore main.pdf
grep -n "^!" main.log | head; echo "latexmk rc=$rc"
exit $rc
