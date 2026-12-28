#!/usr/bin/env bash
# Executa todas as verificações locais do repositório (Fase 1).
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== ruff (estilo) =="
ruff check .
ruff format --check python tests scripts

echo "== READMEs gerados =="
python scripts/gerar_readmes.py --check

echo "== estrutura e links =="
python scripts/validar_estrutura.py

echo "== pytest =="
pytest -q

echo "Todas as verificações passaram."
