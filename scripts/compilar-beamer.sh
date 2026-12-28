#!/usr/bin/env bash
# Compila as aulas e os decks Beamer (pdflatex + biber). Argumentos: filtros de nome.
set -euo pipefail
cd "$(dirname "$0")/.."
python scripts/compilar_beamer.py "$@"
