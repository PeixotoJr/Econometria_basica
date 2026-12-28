# ECO-CH17 — Capítulo 17: Modelos econométricos dinâmicos: modelos autorregressivos e com defasagens distribuídas

**Parte 3 — Tópicos em econometria** · Seções do livro: 17.1 a 17.14 · Duração prevista: 2 horas

> **Pergunta-guia.** Uma campanha de publicidade afeta as vendas só no mês em que é veiculada, ou o efeito se espalha pelos meses seguintes? Qual o efeito total?

## Ementa

O papel do tempo e das defasagens; Estimação *ad hoc* e Koyck; Expectativas adaptativas e ajustamento parcial; Estimação: variáveis instrumentais; Teste $h$ de Durbin; Almon e causalidade de Granger; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Distinguir** modelos de defasagens distribuídas e autorregressivos.
2. **Calcular** multiplicadores de curto e longo prazo, defasagem média e mediana.
3. **Derivar** o modelo de Koyck e suas justificativas econômicas.
4. **Explicar** por que MQO é inconsistente e como usar variáveis instrumentais.
5. **Aplicar** o teste $h$ de Durbin e o teste de causalidade de Granger.

## Pré-requisitos

Cap. 12 (autocorrelação, $d$), Cap. 13 (regressor correlacionado com o erro), séries geométricas: $\sum_{k=0}^{\infty}\lambda^k=1/(1-\lambda)$.

## Hipóteses do modelo

- Defasagens distribuídas e modelos autorregressivos; em modelos com $Y_{t-1}$ e erro autocorrelacionado, MQO é inconsistente.

## Conceitos e equações principais

**Modelos**

- Defasagens distribuídas: curto prazo $\beta_0$, longo prazo $\sum\beta_i$.
- Koyck: $\beta_k=\beta_0\lambda^k$ $\Rightarrow$ $Y_t=\alpha(1-\lambda)+\beta_0X_t+\lambda Y_{t-1}+v_t$.
- Longo prazo $\beta_0/(1-\lambda)$; defasagem média $\lambda/(1-\lambda)$.
- Expectativas adaptativas e ajustamento parcial dão a mesma forma.

**Estimação e testes**

- $Y_{t-1}$ correlacionado com $v_t$: MQO inconsistente (exceto ajustamento parcial).
- VI: $X_{t-1}$ como instrumento.
- $h$ de Durbin no lugar do $d$.
- Almon: pesos polinomiais.
- Granger: precedência temporal.

## Estrutura da aula (slides)

1. O papel do tempo (17.1–17.2)
2. Estimação e Koyck (17.3–17.4)
3. Expectativas e ajustamento (17.5–17.7)
4. Estimação e teste $h$ (17.8–17.10)
5. Exemplos, Almon e Granger (17.11–17.14)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap17_aula.pdf](slides/cap17_aula.pdf) |
| Fonte LaTeX | [cap17_aula.tex](slides/cap17_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap17/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap17/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap17/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [defasagens-koyck](../../../laboratorios/modulos/defasagens-koyck/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 17.4: transformação de Koyck e medidas de defasagem.
- Seções 17.5 a 17.7: racionalizações.
- Seções 17.8 a 17.10: VI e teste $h$.
- Seção 17.11: demanda por moeda no Canadá.
- Seção 17.14: Granger.

**Atividade com dados**

- Com dados mensais do BCB, estime um modelo de ajustamento parcial para o saldo de crédito em função da Selic. Calcule a elasticidade de curto e de longo prazo e teste Granger entre Selic e inflação (IPCA).

**Próxima aula**

- Cap. 18: modelos de equações simultâneas.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 17.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
