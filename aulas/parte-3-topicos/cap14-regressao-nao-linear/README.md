# ECO-CH14 — Capítulo 14: Modelos de regressão não linear

**Parte 3 — Tópicos em econometria** · Seções do livro: 14.1 a 14.5 e Apêndice 14A · Duração prevista: 2 horas

> **Pergunta-guia.** Os usuários de um aplicativo crescem exponencialmente. Se o erro é aditivo, não dá para "tirar o log". Como estimar a taxa de crescimento?

## Ementa

Modelos intrinsecamente lineares e não lineares; Mínimos quadrados não lineares (MQNL); Tentativa e erro; Otimização direta, Gauss-Newton e Newton-Raphson; Exemplos e inferência; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Distinguir** modelos intrinsecamente lineares de intrinsecamente não lineares.
2. **Explicar** por que as equações normais do MQNL não têm solução fechada.
3. **Executar** iterações de Gauss-Newton à mão e em Python.
4. **Interpretar** estimativas de MQNL e seus erros padrão assintóticos.
5. **Comparar** MQNL com a estimação após linearização (log).

## Pré-requisitos

Cap. 2 (linearidade nos parâmetros), Cap. 6 (formas funcionais e erro multiplicativo), série de Taylor de 1ª ordem, derivadas parciais.

## Hipóteses do modelo

- Modelos intrinsecamente não lineares nos parâmetros; estimação por MQNL iterativa (Gauss-Newton).

## Conceitos e equações principais

**Conceitos**

- Intrinsecamente linear: linearizável; não linear: não.
- MQNL: minimiza SQR; equações normais não lineares.
- Solução iterativa: grade, gradiente, Gauss-Newton, Newton-Raphson.

**Cuidados**

- Valores iniciais e mínimos locais.
- Inferência assintótica.
- $R^2$ apenas descritivo.
- A forma do erro decide entre MQNL e log.

## Estrutura da aula (slides)

1. Intrinsecamente linear $\times$ não linear (14.1)
2. Estimação por MQNL (14.2–14.3)
3. Abordagens de estimação (14.4)
4. Resultados e inferência (14.4–14.5)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap14_aula.pdf](slides/cap14_aula.pdf) |
| Fonte LaTeX | [cap14_aula.tex](slides/cap14_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap14/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap14/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap14/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [mq-nao-lineares](../../../laboratorios/modulos/mq-nao-lineares/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 14.1: modelos intrinsecamente lineares e não lineares.
- Seções 14.3 e 14.4: tentativa e erro e algoritmos.
- Seção 14.5: exemplos ilustrativos.
- Apêndice 14A: derivação de Gauss-Newton.

**Atividade com dados**

- Com a série de casos acumulados de uma epidemia ou de clientes de uma fintech, ajuste um modelo logístico por `curve\_fit`. Teste diferentes valores iniciais e compare a saturação estimada.

**Próxima aula**

- Cap. 15: variável dependente binária: MPL, logit e probit.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 14.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
