# Scripts

| Script | Função |
|---|---|
| `validar-projeto.sh` | Roda todas as verificações locais (estilo, geradores em modo `--check`, estrutura, pytest, portal e, com `node_modules`, ESLint e testes dos laboratórios) |
| `compilar_beamer.py` / `compilar-beamer.sh` | Compila aulas e decks (pdflatex + biber) e acusa *Overfull \vbox*; no CI, `--sem-copiar --artefatos build/pdf` guarda PDFs e logs e gera anotações e resumo |
| `executar-exemplos.sh` | Executa os 22 `exemplo.py` |
| `gerar_bases.py` | Gera os CSV de `dados/` (fixos e simulados com semente) e o dicionário de dados |
| `gerar_exemplos.py` | Gera `exemplo.ipynb` e `README.md` (com a saída esperada) a partir de cada `exemplo.py` |
| `gerar_exercicios.py` | Lista os exercícios resolvidos de cada aula (páginas no PDF), as atividades com dados e os gabaritos |
| `gerar_laboratorios.py` / `labs_registro.py` | Páginas dos 17 laboratórios, índice e `js/dados.js`, a partir do registro |
| `gerar_site.py` | Portal em `_site/` (11 áreas e 22 páginas de capítulo); `--repositorio` ativa Colab e Binder |
| `validar_site.py` | Links, âncoras, `lang`, `<title>`, um `<h1>`, `alt` e `aria-label` no portal gerado |
| `gerar_readmes.py` | READMEs dos capítulos, índice dos exemplos e tabela do README principal |
| `sugerir_valores.py` | Encontra nos `.tex` os números produzidos pelos exemplos e grava o JSON dos testes de reprodutibilidade |
| `validar_estrutura.py` | Diretórios obrigatórios, metadados, links e âncoras, caminhos absolutos, material de terceiros |
| `config.json` | Repositório GitHub e URL do portal (vazios até a publicação) |

Todos os geradores aceitam `--check`, que não grava nada e falha se algum arquivo estiver desatualizado.
