# ECO-CH12 — Capítulo 12: Autocorrelação: o que acontece se os termos de erro são correlacionados?

**Parte 2 — Relaxamento das hipóteses do modelo clássico** · Seções do livro: 12.1 a 12.13 · Duração prevista: 2 horas

> **Pergunta-guia.** Em séries temporais, um choque de hoje persiste amanhã. O que isso faz com os erros padrão do MQO? Como detectar e corrigir?

## Ementa

Natureza e causas; MQO e o estimador MELNT sob AR(1); Consequências; Detecção: gráficos, carreiras, Durbin-Watson, Breusch-Godfrey; Especificação errada $\times$ autocorrelação pura; Correção: MQG, MQGF e Newey-West; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Definir** autocorrelação e o esquema AR(1).
2. **Explicar** por que o MQO deixa de ser eficiente e por que os ep usuais enganam.
3. **Aplicar** o teste das carreiras, o $d$ de Durbin-Watson e o teste de Breusch-Godfrey.
4. **Distinguir** autocorrelação pura de erro de especificação.
5. **Corrigir** com diferença generalizada (MQG/MQGF) ou com ep de Newey-West.

## Pré-requisitos

Caps. 3 a 11 (hipótese 5 do MCRL, MQG do Cap. 11); noções de séries temporais e defasagens.

## Hipóteses do modelo

- Relaxa-se a ausência de autocorrelação: $\operatorname{cov}(u_t,u_s)\neq 0$, tipicamente AR(1) $u_t=\rho u_{t-1}+\varepsilon_t$.

## Conceitos e equações principais

**Diagnóstico**

- AR(1): $u_t=\rho u_{t-1}+\varepsilon_t$.
- MQO: não viesado, ineficiente; ep subestimados se $\rho>0$.
- Gráficos, carreiras, $d\approx2(1-\hat{\rho})$, BG ($(n-p)R^2\sim\chi^2_p$).
- Verifique especificação antes de "corrigir".

**Correção**

- Diferença generalizada (MQG) com $\rho$ conhecido.
- MQGF: $\hat{\rho}$ do $d$, dos resíduos ou Cochrane-Orcutt.
- Primeiras diferenças se $\rho\approx1$.
- Newey-West (CHA) em amostras grandes.

## Estrutura da aula (slides)

1. Natureza do problema (12.1)
2. MQO e consequências (12.2–12.5)
3. Detecção (12.6)
4. Especificação errada $\times$ AC pura (12.7–12.8)
5. Correção (12.9–12.11)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap12_aula.pdf](slides/cap12_aula.pdf) |
| Fonte LaTeX | [cap12_aula.tex](slides/cap12_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap12/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap12/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap12/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [autocorrelacao](../../../laboratorios/modulos/autocorrelacao/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 12.4: consequências.
- Seção 12.6: carreiras, Durbin-Watson e Breusch-Godfrey.
- Seção 12.8: especificação errada $\times$ autocorrelação pura.
- Seções 12.9 a 12.11: MQG, Newey-West e comparação.

**Atividade com dados**

- Com séries mensais do SGS/BCB (ex.: concessões de crédito e Selic), estime uma regressão em níveis, calcule $d$ e BG, e compare MQO, Newey-West e GLSAR. Os resultados mudam?

**Próxima aula**

- Cap. 13: especificação de modelos e testes de diagnóstico.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 12.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
