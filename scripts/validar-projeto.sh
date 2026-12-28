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
python scripts/gerar_laboratorios.py --check
python tests/laboratorios/gerar_referencias.py --check

echo "== estrutura e links =="
python scripts/validar_estrutura.py

echo "== pytest (inclui reprodutibilidade e sincronia dos notebooks) =="
pytest -q

echo "== portal =="
python scripts/gerar_site.py
python scripts/validar_site.py

if command -v npm >/dev/null && [ -d node_modules ]; then
  echo "== laboratórios (JavaScript) =="
  npm run --silent lint
  npm test --silent
  if [ -x "${CHROME:-/usr/bin/google-chrome}" ]; then
    npm run --silent test:ui
    node tests/laboratorios/ui.mjs --raiz _site   # laboratórios dentro do portal
  fi
else
  echo "AVISO: npm/node_modules ausentes; rode 'npm ci' para testar os laboratórios."
fi

echo "Todas as verificações passaram."
echo "Opcional: pytest -m lento (executa os notebooks) e scripts/compilar-beamer.sh."
