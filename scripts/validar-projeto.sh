#!/usr/bin/env bash
# Executa todas as verificações locais do repositório.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== ruff (estilo) =="
ruff check .
ruff format --check python tests scripts

echo "== arquivos gerados estão atualizados =="
python scripts/gerar_bases.py --check
python scripts/gerar_readmes.py --check
python scripts/gerar_exercicios.py --check

echo "== estrutura e links =="
python scripts/validar_estrutura.py

echo "== pytest (inclui reprodutibilidade e sincronia dos notebooks) =="
pytest -q

echo "Todas as verificações passaram."
echo "Opcional: pytest -m lento (executa os notebooks) e scripts/compilar-beamer.sh."
