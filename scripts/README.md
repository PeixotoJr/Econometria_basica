# Scripts

| Script | Função |
|---|---|
| `validar-projeto.sh` | Roda todas as verificações locais (estilo, geradores em modo `--check`, estrutura, pytest) |
| `compilar_beamer.py` / `compilar-beamer.sh` | Compila aulas e decks (pdflatex + biber) e acusa *Overfull \vbox* |
| `executar-exemplos.sh` | Executa os 22 `exemplo.py` |
| `gerar_bases.py` | Gera os CSV de `dados/` (fixos e simulados com semente) e o dicionário de dados |
| `gerar_exemplos.py` | Gera `exemplo.ipynb` e `README.md` (com a saída esperada) a partir de cada `exemplo.py` |
| `gerar_exercicios.py` | Lista os exercícios resolvidos de cada aula (páginas no PDF), as atividades com dados e os gabaritos |
| `gerar_readmes.py` | READMEs dos capítulos, índice dos exemplos e tabela do README principal |
| `sugerir_valores.py` | Encontra nos `.tex` os números produzidos pelos exemplos e grava o JSON dos testes de reprodutibilidade |
| `validar_estrutura.py` | Diretórios obrigatórios, metadados, links e âncoras, caminhos absolutos, material de terceiros |
| `config.json` | Repositório GitHub e URL do portal (vazios até a publicação) |

Todos os geradores aceitam `--check`, que não grava nada e falha se algum arquivo estiver desatualizado.
