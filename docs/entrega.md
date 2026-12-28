# Relatório de entrega

Repositório: <https://github.com/PeixotoJr/Econometria_basica> · Portal: <https://peixotojr.github.io/Econometria_basica/> · Data: 28/12/2026.

Projeto construído em cinco fases (estruturação, migração, portal e laboratórios, automação, validação e publicação); cada fase é um commit e está descrita no [CHANGELOG](../CHANGELOG.md).

## 1. Árvore de diretórios

```text
Econometria_basica/
├── aulas/                 # 22 capítulos em 4 partes: slides (.tex/.pdf), exercícios, notas de aula
├── slides/                # deck completo, deck de síntese e template UNIFOR (libs/)
├── python/
│   ├── econometria/       # pacote comum: dados, estimação, diagnóstico, gráficos, relatório
│   └── capitulos/capNN/   # exemplo.py (fonte), exemplo.ipynb e README com a saída esperada
├── dados/                 # didaticos/ (29 bases) e livro/ (4 tabelas citadas) + dicionário
├── laboratorios/          # 17 laboratórios HTML/JS, biblioteca comum e KaTeX local
├── exercicios/            # índice por capítulo, nível 3 (com dados) e gabaritos
├── projetos/  avaliacoes/ # estrutura criada (conteúdo pendente)
├── site/                  # recursos do portal (CSS, JS, ícone); páginas geradas em _site/
├── templates/             # modelos de aula Beamer, exemplo Python, exercício e laboratório
├── tests/                 # unitários, validação, reprodutibilidade, notebooks, laboratórios
├── scripts/               # geradores (--check), compilação, validação, config.json
├── docs/                  # plano de ensino, objetivos, metodologia, notação, FAQ, automação
└── .github/               # 4 workflows, Dependabot, modelos de issue e de pull request
```

## 2. Componentes

| Componente | Descrição |
|---|---|
| Aulas | 22 aulas de 2 h no template UNIFOR; cada exercício resolvido tem um frame com o enunciado e outro com enunciado e resolução |
| Python | 22 exemplos executáveis (`resultados()` devolve os números usados nos slides); notebooks gerados a partir dos scripts, com links para Colab e Binder |
| Dados | 33 bases em CSV com dicionário; as simuladas são reproduzidas por semente em `scripts/gerar_bases.py` |
| Laboratórios | 17 simulações com cálculos reais (MQO, testes, Monte Carlo, MV, MQ2E, ARIMA), passo a passo, validadas contra statsmodels/SciPy/linearmodels |
| Portal | 32 páginas geradas do conteúdo (11 áreas e 22 páginas de capítulo), validadas quanto a links e acessibilidade básica |
| Automação | 4 workflows (Python, Beamer, laboratórios, publicação) e Dependabot |
| Governança | README, CONTRIBUTING, CODE_OF_CONDUCT, CHANGELOG, CITATION.cff, licenças (MIT para código, CC BY-NC-SA 4.0 para conteúdo), modelos de issue e PR |

## 3. Capítulos implementados

**22 de 22.** Todos têm aula (PDF), exemplo Python com notebook, exercícios e página no portal; 21 têm laboratório associado (o Cap. 1, introdutório, não tem simulação própria).

## 4. Arquivos e artefatos

392 arquivos versionados, entre eles: 22 aulas + 2 decks (`.tex` e `.pdf`), 22 scripts e 22 notebooks, 33 CSV, 17 laboratórios, 4 workflows. Artefatos gerados no GitHub Actions: `slides-pdf` (PDFs compilados), `relatorios-pytest` (JUnit) e `capturas-laboratorios` (PNG).

## 5. Testes Python e de reprodutibilidade

- `ruff` (estilo e formatação): sem problemas.
- `pytest`: 654 testes, incluindo **593 números dos slides** conferidos contra a saída do código (tolerância de meia unidade na última casa exibida); 22 notebooks executados (`pytest -m lento`).
- Os 22 scripts executam sem erro; os notebooks também foram executados fora do repositório (simulando o Colab), com os mesmos resultados.
- Laboratórios: 13 testes de cálculo (Node.js), ESLint e 17/17 laboratórios no Chrome sem interface.

## 6. Compilação LaTeX

24/24 documentos (22 aulas e 2 decks) compilam com `pdflatex → biber → pdflatex ×2` (TeX Live 2023), sem erros e sem `Overfull \vbox` acima de 1 pt. Restam dois `Overfull \hbox` (3,5 pt no Cap. 4 e 2,3 pt no deck completo, menos de 1,2 mm), relatados como avisos.

## 7. GitHub Actions

Situação em 28/12/2026, após as correções (commit "Arredondamento dos relatórios independente do processador"):

| Workflow | Situação | Observação |
|---|---|---|
| Validação Python | ✅ aprovado | 654 testes e 22 notebooks no *runner* |
| Compilação Beamer | ✅ aprovado | 24/24 documentos; roda quando um `.tex` ou o compilador muda |
| Validação dos laboratórios | ✅ aprovado | 17/17 laboratórios no Chrome do *runner* |
| Publicação do portal | ✅ aprovado | publica a cada *push* na `main` |

A primeira execução revelou três diferenças entre a máquina de testes e o *runner* (falta de `pdftotext`, últimos dígitos do BLAS e arredondamento de valores exatamente no meio), corrigidas e descritas em [automacao.md](automacao.md#primeira-execução-no-github-28122026). Os selos no topo do [README](../README.md) mostram a situação atual.

## 8. GitHub Pages

Publicado pelo workflow `deploy-pages.yml` (fonte "GitHub Actions") em <https://peixotojr.github.io/Econometria_basica/>, atualizado a cada *push* na `main`. Conferido num navegador: página inicial, páginas de capítulo (com links para slides, notebook, Colab, Binder e laboratório) e um laboratório em funcionamento. O link do Colab abre o notebook; a execução no Colab exige conta Google e foi simulada localmente (notebook executado fora do repositório). O Binder não foi aberto: a primeira construção do ambiente leva vários minutos.

## 9. Instruções de atualização

Antes de qualquer *pull request*: `./scripts/validar-projeto.sh`.

| Para adicionar | Passos |
|---|---|
| Capítulo ou seção | Edite `aulas/capitulos.json`; crie a aula a partir de `templates/beamer/aula_modelo.tex`; compile com `python scripts/compilar_beamer.py capNN`; rode `scripts/gerar_readmes.py` e `scripts/gerar_exercicios.py` |
| Exemplo Python | Copie `templates/notebook/exemplo_modelo.py` para `python/capitulos/capNN/exemplo.py`; rode `scripts/gerar_exemplos.py`; registre os números dos slides com `scripts/sugerir_valores.py --gravar` (revise o diff) |
| Exercício | Use `templates/exercicios/exercicio_modelo.md`; exercícios resolvidos nos slides entram como par de frames (enunciado; enunciado e resolução) e são listados por `scripts/gerar_exercicios.py` |
| Base de dados | Acrescente-a em `scripts/gerar_bases.py` (com semente, se simulada, ou fonte e licença, se pública) e rode o script, que atualiza o dicionário |
| Laboratório | Copie `templates/laboratorios/lab_modelo.js` para `laboratorios/modulos/<slug>/lab.js`, registre-o em `scripts/labs_registro.py` e rode `scripts/gerar_laboratorios.py`; valide com `npm test` e `npm run test:ui` |
| Publicação | Automática: um *push* (ou *merge*) na `main` publica o portal |

## 10. Pendências

- **Notas de aula** em texto corrido: aparecem no portal como "em desenvolvimento".
- **Projetos** (`projetos/`) e **avaliações** (`avaliacoes/`): estrutura e README criados, sem enunciados, listas, quizzes, provas-modelo nem rubricas.
- **Gabaritos** dos exercícios do livro: só o índice; os exercícios resolvidos estão nos slides.
- Dois `Overfull \hbox` pequenos nos slides (seção 6).
- Proteção da branch `main` (exigir os workflows antes do *merge*): configuração do GitHub a cargo do responsável, descrita em [automacao.md](automacao.md).
- O teste de interface dos laboratórios cobre todos os módulos, mas confere números específicos em 7 deles.

## 11. Limitações da verificação bibliográfica

- A base é o PDF da 5ª edição (AMGH, 2011) fornecido pelo professor. As seções citadas nas aulas e nos laboratórios seguem a numeração desse PDF.
- As tabelas 2.1, 2.4, 3.2 e 10.5 foram digitadas a partir do PDF e conferidas pelas regressões que o livro apresenta com elas (como a de salário e escolaridade da Seção 3.6), salvo arredondamento na última casa.
- Os demais exemplos numéricos usam **dados didáticos** (simulados ou construídos), não os do livro; os números dos slides vêm do código, não do livro.
- Os exercícios recomendados do livro são indicados por capítulo/seção, sem reprodução dos enunciados; a numeração individual dos exercícios não foi conferida item a item.
- Não houve conferência com outras edições nem com a errata da editora.
