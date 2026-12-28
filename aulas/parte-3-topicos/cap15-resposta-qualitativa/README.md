# ECO-CH15 — Capítulo 15: Modelos de regressão de resposta qualitativa

**Parte 3 — Tópicos em econometria** · Seções do livro: 15.1 a 15.13 · Duração prevista: 2 horas

> **Pergunta-guia.** Qual a probabilidade de um candidato ser aprovado num processo seletivo, dada sua nota? Por que não usar simplesmente MQO com $Y\in\{0,1\}$?

## Ementa

Natureza dos modelos de resposta qualitativa; Modelo de probabilidade linear (MPL); Logit: chances, estimação, interpretação; Probit e comparação logit $\times$ probit; Tobit e Poisson; Outros modelos e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Identificar** situações com variável dependente binária, censurada ou de contagem.
2. **Explicar** as limitações do MPL.
3. **Estimar** e **interpretar** logit e probit: coeficientes, razão de chances e efeitos marginais.
4. **Avaliar** o ajuste: razão de verossimilhança, pseudo-$R^2$, taxa de acertos.
5. **Reconhecer** quando usar tobit e regressão de Poisson.

## Pré-requisitos

Cap. 4 (máxima verossimilhança), Cap. 9 (dummies como regressores), Cap. 11 (MQP) e Cap. 14 (estimação iterativa).

## Hipóteses do modelo

- Variável dependente binária; MPL, logit e probit com probabilidades limitadas a $[0,1]$ nos dois últimos.

## Conceitos e equações principais

**Modelos binários**

- MPL: simples, mas $\hat{P}\notin[0,1]$, heterocedástico.
- Logit: $\ln[P/(1-P)]=\beta_1+\beta_2X$; $e^{\beta_2}$ = razão de chances.
- Probit: $P=\Phi(\beta_1+\beta_2X)$.
- Efeito marginal: $\beta_2P(1-P)$ (logit), $\beta_2\phi(\cdot)$ (probit).
- Estimação por MV; RV, pseudo-$R^2$, acertos.

**Outros**

- Agrupados: glogit por MQP.
- Censura: tobit.
- Contagens: Poisson ($e^{\beta}$ = efeito proporcional).
- Ordenados e multinomiais.

## Estrutura da aula (slides)

1. Natureza e MPL (15.1–15.3)
2. O modelo logit (15.5–15.8)
3. O modelo probit (15.9–15.10)
4. Tobit e Poisson (15.11–15.12)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap15_aula.pdf](slides/cap15_aula.pdf) |
| Fonte LaTeX | [cap15_aula.tex](slides/cap15_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap15/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap15/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap15/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [logit-probit](../../../laboratorios/modulos/logit-probit/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 15.2: os problemas do MPL.
- Seções 15.5 a 15.8: logit (agrupado e individual).
- Seções 15.9 e 15.10: probit e comparação.
- Seções 15.11 e 15.12: tobit e Poisson.

**Atividade com dados**

- Com a PNAD Contínua, estime um logit para a probabilidade de ter emprego formal em função de escolaridade, idade, sexo e região. Reporte razões de chances e efeitos marginais médios.

**Próxima aula**

- Cap. 16: modelos com dados em painel.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 15.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
