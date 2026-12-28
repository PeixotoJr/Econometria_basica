#!/usr/bin/env bash
# Executa os exemplos de todos os capítulos e para no primeiro erro.
set -euo pipefail
cd "$(dirname "$0")/.."
export MPLBACKEND=Agg
for f in python/capitulos/cap*/exemplo.py; do
    echo "== $f"
    python "$f" > /dev/null
done
echo "Todos os exemplos executaram sem erro."
