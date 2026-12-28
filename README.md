# Econometria Básica

**Da teoria aos dados: aprendendo a formular, estimar e interpretar modelos econométricos.**

Disciplina **Econometria** — Universidade de Fortaleza (UNIFOR), CCG — Centro de Gestão e Comunicação.
Professor: Me. Júlio Peixoto · <julio.peixoto@unifor.br>

Material didático, slides, códigos em Python, bases de dados e laboratórios interativos da disciplina Econometria, baseada em Gujarati e Porter, *Econometria Básica* (5ª ed.).

> **Situação do repositório:** em construção, por fases. Concluídas: **Fase 1 (estruturação)** e **Fase 2 (migração)** — 22 aulas, 22 exemplos em Python com notebooks, 33 bases de dados e testes de reprodutibilidade. Os laboratórios e o portal (Fase 3) aparecem como "em desenvolvimento", sem link. Veja o [CHANGELOG](CHANGELOG.md).

## Sumário

- [Descrição](#descrição)
- [Objetivos](#objetivos)
- [Conteúdo programático](#conteúdo-programático)
- [Navegação por capítulo](#navegação-por-capítulo)
- [Tecnologias](#tecnologias)
- [Organização do repositório](#organização-do-repositório)
- [Ambiente Python](#ambiente-python)
- [Compilação dos slides](#compilação-dos-slides)
- [Laboratórios interativos](#laboratórios-interativos)
- [Como contribuir](#como-contribuir)
- [Referências](#referências)
- [Licença e direitos](#licença-e-direitos)

## Descrição

Este repositório reúne o material da disciplina de Econometria para cursos de graduação em Economia, Administração, Ciências Contábeis, Engenharia e áreas correlatas. O conteúdo segue os 22 capítulos de GUJARATI e PORTER (2011). Cada capítulo combina:

- aula em LaTeX/Beamer no template institucional UNIFOR;
- notas de aula autorais;
- exemplos em Python (script e notebook) com saída reprodutível;
- exercícios resolvidos e propostos;
- laboratório interativo no navegador.

A sequência pedagógica de cada aula é: **problema econômico → intuição → conceito econométrico → modelo matemático → estimação → interpretação → aplicação**.

## Objetivos

Ao concluir a disciplina, o estudante deverá ser capaz de:

1. formular um problema econômico como modelo de regressão, explicitando suas hipóteses;
2. estimar modelos por mínimos quadrados ordinários, MQO (*ordinary least squares*, OLS), e por métodos alternativos quando as hipóteses clássicas falham;
3. realizar inferência (intervalos de confiança, testes $t$ e $F$) e interpretá-la em termos estatísticos e econômicos;
4. diagnosticar multicolinearidade, heterocedasticidade (*heteroskedasticity*), autocorrelação (*autocorrelation*) e erros de especificação, aplicando as correções adequadas;
5. trabalhar com variáveis binárias, modelos não lineares, de resposta qualitativa, dados em painel, modelos dinâmicos e equações simultâneas;
6. analisar séries temporais: estacionariedade, raiz unitária (*unit root*), cointegração e previsão;
7. executar todas essas análises em Python, de forma reprodutível.

## Conteúdo programático

| Parte | Capítulos | Tema |
|---|---|---|
| 1 | 1–9 | Modelos de regressão com equação única |
| 2 | 10–13 | Relaxamento das hipóteses do modelo clássico |
| 3 | 14–17 | Tópicos em econometria |
| 4 | 18–22 | Modelos de equações simultâneas e econometria de séries temporais |

O detalhamento por semana está no [plano de ensino](docs/plano-de-ensino.md).

## Navegação por capítulo

Cada número de capítulo leva ao README do capítulo (ementa, objetivos, equações e materiais). A tabela é gerada por `scripts/gerar_readmes.py`, que só cria links para arquivos existentes.

<!-- TABELA-CAPITULOS:INICIO -->
| Cap. | Conteúdo | Slides | Python | Laboratório |
|---|---|---|---|---|
| [01](aulas/parte-1-equacao-unica/cap01-natureza-regressao/README.md) | Natureza da análise de regressão | [PDF](aulas/parte-1-equacao-unica/cap01-natureza-regressao/slides/cap01_aula.pdf) | [Notebook](python/capitulos/cap01/exemplo.ipynb) | — |
| [02](aulas/parte-1-equacao-unica/cap02-duas-variaveis-ideias/README.md) | Regressão com duas variáveis: ideias básicas | [PDF](aulas/parte-1-equacao-unica/cap02-duas-variaveis-ideias/slides/cap02_aula.pdf) | [Notebook](python/capitulos/cap02/exemplo.ipynb) | em desenvolvimento |
| [03](aulas/parte-1-equacao-unica/cap03-estimacao-mqo/README.md) | Estimação por MQO | [PDF](aulas/parte-1-equacao-unica/cap03-estimacao-mqo/slides/cap03_aula.pdf) | [Notebook](python/capitulos/cap03/exemplo.ipynb) | em desenvolvimento |
| [04](aulas/parte-1-equacao-unica/cap04-mcrln/README.md) | Modelo clássico de regressão linear normal | [PDF](aulas/parte-1-equacao-unica/cap04-mcrln/slides/cap04_aula.pdf) | [Notebook](python/capitulos/cap04/exemplo.ipynb) | em desenvolvimento |
| [05](aulas/parte-1-equacao-unica/cap05-intervalos-testes/README.md) | Estimação de intervalo e teste de hipóteses | [PDF](aulas/parte-1-equacao-unica/cap05-intervalos-testes/slides/cap05_aula.pdf) | [Notebook](python/capitulos/cap05/exemplo.ipynb) | em desenvolvimento |
| [06](aulas/parte-1-equacao-unica/cap06-extensoes-duas-variaveis/README.md) | Extensões do modelo de duas variáveis | [PDF](aulas/parte-1-equacao-unica/cap06-extensoes-duas-variaveis/slides/cap06_aula.pdf) | [Notebook](python/capitulos/cap06/exemplo.ipynb) | em desenvolvimento |
| [07](aulas/parte-1-equacao-unica/cap07-multipla-estimacao/README.md) | Regressão múltipla: estimação | [PDF](aulas/parte-1-equacao-unica/cap07-multipla-estimacao/slides/cap07_aula.pdf) | [Notebook](python/capitulos/cap07/exemplo.ipynb) | em desenvolvimento |
| [08](aulas/parte-1-equacao-unica/cap08-multipla-inferencia/README.md) | Regressão múltipla: inferência | [PDF](aulas/parte-1-equacao-unica/cap08-multipla-inferencia/slides/cap08_aula.pdf) | [Notebook](python/capitulos/cap08/exemplo.ipynb) | em desenvolvimento |
| [09](aulas/parte-1-equacao-unica/cap09-variaveis-binarias/README.md) | Variáveis binárias (dummies) | [PDF](aulas/parte-1-equacao-unica/cap09-variaveis-binarias/slides/cap09_aula.pdf) | [Notebook](python/capitulos/cap09/exemplo.ipynb) | em desenvolvimento |
| [10](aulas/parte-2-relaxamento-hipoteses/cap10-multicolinearidade/README.md) | Multicolinearidade | [PDF](aulas/parte-2-relaxamento-hipoteses/cap10-multicolinearidade/slides/cap10_aula.pdf) | [Notebook](python/capitulos/cap10/exemplo.ipynb) | em desenvolvimento |
| [11](aulas/parte-2-relaxamento-hipoteses/cap11-heterocedasticidade/README.md) | Heterocedasticidade | [PDF](aulas/parte-2-relaxamento-hipoteses/cap11-heterocedasticidade/slides/cap11_aula.pdf) | [Notebook](python/capitulos/cap11/exemplo.ipynb) | em desenvolvimento |
| [12](aulas/parte-2-relaxamento-hipoteses/cap12-autocorrelacao/README.md) | Autocorrelação | [PDF](aulas/parte-2-relaxamento-hipoteses/cap12-autocorrelacao/slides/cap12_aula.pdf) | [Notebook](python/capitulos/cap12/exemplo.ipynb) | em desenvolvimento |
| [13](aulas/parte-2-relaxamento-hipoteses/cap13-especificacao-diagnostico/README.md) | Especificação e diagnóstico | [PDF](aulas/parte-2-relaxamento-hipoteses/cap13-especificacao-diagnostico/slides/cap13_aula.pdf) | [Notebook](python/capitulos/cap13/exemplo.ipynb) | em desenvolvimento |
| [14](aulas/parte-3-topicos/cap14-regressao-nao-linear/README.md) | Regressão não linear | [PDF](aulas/parte-3-topicos/cap14-regressao-nao-linear/slides/cap14_aula.pdf) | [Notebook](python/capitulos/cap14/exemplo.ipynb) | em desenvolvimento |
| [15](aulas/parte-3-topicos/cap15-resposta-qualitativa/README.md) | Resposta qualitativa (logit e probit) | [PDF](aulas/parte-3-topicos/cap15-resposta-qualitativa/slides/cap15_aula.pdf) | [Notebook](python/capitulos/cap15/exemplo.ipynb) | em desenvolvimento |
| [16](aulas/parte-3-topicos/cap16-dados-painel/README.md) | Dados em painel | [PDF](aulas/parte-3-topicos/cap16-dados-painel/slides/cap16_aula.pdf) | [Notebook](python/capitulos/cap16/exemplo.ipynb) | em desenvolvimento |
| [17](aulas/parte-3-topicos/cap17-modelos-dinamicos/README.md) | Modelos dinâmicos | [PDF](aulas/parte-3-topicos/cap17-modelos-dinamicos/slides/cap17_aula.pdf) | [Notebook](python/capitulos/cap17/exemplo.ipynb) | em desenvolvimento |
| [18](aulas/parte-4-simultaneas-series/cap18-equacoes-simultaneas/README.md) | Equações simultâneas | [PDF](aulas/parte-4-simultaneas-series/cap18-equacoes-simultaneas/slides/cap18_aula.pdf) | [Notebook](python/capitulos/cap18/exemplo.ipynb) | em desenvolvimento |
| [19](aulas/parte-4-simultaneas-series/cap19-identificacao/README.md) | O problema da identificação | [PDF](aulas/parte-4-simultaneas-series/cap19-identificacao/slides/cap19_aula.pdf) | [Notebook](python/capitulos/cap19/exemplo.ipynb) | em desenvolvimento |
| [20](aulas/parte-4-simultaneas-series/cap20-metodos-eq-simultaneas/README.md) | Métodos de equações simultâneas | [PDF](aulas/parte-4-simultaneas-series/cap20-metodos-eq-simultaneas/slides/cap20_aula.pdf) | [Notebook](python/capitulos/cap20/exemplo.ipynb) | em desenvolvimento |
| [21](aulas/parte-4-simultaneas-series/cap21-series-temporais-conceitos/README.md) | Séries temporais: conceitos | [PDF](aulas/parte-4-simultaneas-series/cap21-series-temporais-conceitos/slides/cap21_aula.pdf) | [Notebook](python/capitulos/cap21/exemplo.ipynb) | em desenvolvimento |
| [22](aulas/parte-4-simultaneas-series/cap22-series-temporais-previsao/README.md) | Séries temporais: previsão | [PDF](aulas/parte-4-simultaneas-series/cap22-series-temporais-previsao/slides/cap22_aula.pdf) | [Notebook](python/capitulos/cap22/exemplo.ipynb) | em desenvolvimento |
<!-- TABELA-CAPITULOS:FIM -->

## Tecnologias

| Área | Ferramentas |
|---|---|
| Linguagem | Python 3.11 ou superior |
| Econometria | statsmodels, linearmodels, SciPy |
| Dados e cálculo | pandas, NumPy |
| Gráficos | Matplotlib |
| Previsão complementar | scikit-learn |
| Notebooks | Jupyter |
| Slides | LaTeX/Beamer, biblatex/biber, TikZ, PGFPlots |
| Portal e laboratórios | HTML5, CSS3, JavaScript, SVG, Canvas, KaTeX |
| Qualidade | ruff, pytest |
| Automação | GitHub Actions, GitHub Pages |

## Organização do repositório

```
econometria-basica/
├── aulas/            # 22 capítulos em 4 partes: README, slides, notas, exercícios
├── slides/           # decks completo (2 slides/cap.) e de síntese (1 slide/cap.); libs/
├── python/           # pacote econometria/, exemplos por capítulo, notebooks
├── dados/            # didaticos/, livro/ (somente referências), publicos/
├── laboratorios/     # laboratórios interativos em HTML/JS
├── exercicios/       # exercícios por nível e gabaritos
├── projetos/         # projetos práticos com dados
├── avaliacoes/       # listas, quizzes, provas-modelo e rubricas
├── templates/        # modelos de slide, notebook, exercício e laboratório
├── tests/            # unitários, reprodutibilidade, notebooks, validação
├── scripts/          # geração de READMEs, compilação e validação
├── site/             # portal (GitHub Pages)
├── docs/             # plano de ensino, objetivos, metodologia, notação, FAQ
└── .github/          # workflows, modelos de issue e de pull request
```

Princípio de organização: o **conteúdo acadêmico** (`aulas/`, `exercicios/`, `avaliacoes/`), a **implementação computacional** (`python/`, `laboratorios/`), os **dados** (`dados/`) e a **publicação** (`site/`) ficam separados.

## Ambiente Python

Requer Python 3.11 ou superior.

Com `venv`:

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .                   # instala o pacote econometria em modo editável
```

Com `conda`:

```bash
conda create -n econometria python=3.11
conda activate econometria
pip install -r requirements.txt
pip install -e .
```

Para conferir a instalação:

```bash
python -c "import econometria; print(econometria.__version__)"
ruff check .
pytest
```

Para executar um exemplo:

```bash
python python/capitulos/cap03/exemplo.py
```

Os 22 exemplos estão indexados em [python/capitulos/README.md](python/capitulos/README.md). Cada um tem a função `resultados()`, que devolve os números exibidos nos slides; `pytest -m reprodutibilidade` confere esses números.

## Compilação dos slides

Requer uma distribuição TeX com `pdflatex`, `biber`, `babel` (português), `beamer`, `beamerposter`, `tikz` e `pgfplots`. Os PDFs já compilados estão versionados ao lado de cada `.tex`.

```bash
python scripts/compilar_beamer.py          # 22 aulas e 2 decks
python scripts/compilar_beamer.py cap05    # só uma aula
```

O script compila numa pasta temporária com o template de `slides/libs/` (`pdflatex → biber → pdflatex → pdflatex`) e acusa erros e conteúdo que excede o slide. Detalhes em [slides/README.md](slides/README.md).

## Laboratórios interativos

Os laboratórios ficarão em [`laboratorios/`](laboratorios/) e serão publicados no portal da disciplina (Fase 3). Cada um terá explicação do conceito, simulação com cálculos reais, controles de parâmetros, execução passo a passo e referência à seção do livro e ao notebook correspondentes.

## Como contribuir

Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e o [Código de Conduta](CODE_OF_CONDUCT.md). Erros conceituais ou de cálculo devem ser relatados pelos modelos de *issue* do repositório.

## Referências

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011.
- Lista completa em [docs/referencias.md](docs/referencias.md). Forma de citar este repositório: [CITATION.cff](CITATION.cff).

## Licença e direitos

- **Código** (Python, JavaScript, scripts): licença MIT — ver [LICENSE](LICENSE).
- **Material didático autoral** (notas, slides, exercícios, textos dos laboratórios): CC BY-NC-SA 4.0 — ver [LICENSE-CONTEUDO.md](LICENSE-CONTEUDO.md).
- **Materiais de terceiros** (o livro, as quatro tabelas do livro em `dados/livro/`, a marca UNIFOR): **não** são cobertos por essas licenças. O livro não é distribuído aqui; as tabelas foram incluídas com citação (ver [dados/livro/README.md](dados/livro/README.md)).
