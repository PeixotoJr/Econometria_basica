# Scripts

| Script | Função | Situação |
|---|---|---|
| `gerar_readmes.py` | Gera os READMEs dos capítulos e a tabela do README principal a partir de `aulas/capitulos.json`; `--check` só verifica | implementado |
| `validar_estrutura.py` | Verifica diretórios obrigatórios, metadados e links relativos em todos os Markdown | implementado |
| `config.json` | Repositório GitHub e URL do portal (vazios até a publicação) | implementado |
| `validar-projeto.sh` | Executa ruff, pytest e as validações acima | implementado |
| `compilar-beamer.sh` | Compila as aulas (pdflatex + biber) e acusa *Overfull vbox* | em desenvolvimento (Fase 2) |
| `executar-exemplos.sh` | Executa todos os `exemplo.py` | em desenvolvimento (Fase 2) |
