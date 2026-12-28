# ECO-CH02 — Capítulo 2: Análise de regressão com duas variáveis: algumas ideias básicas

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 2.1 a 2.7 · Duração prevista: 2 horas

> **Pergunta-guia.** Se conhecêssemos **toda** a população, como descreveríamos a relação entre renda e consumo? E o que muda quando temos só uma **amostra**?

## Ementa

Um exemplo hipotético (população); Função de regressão populacional; O significado de "linear"; Especificação estocástica e erro; Função de regressão amostral; Exemplos ilustrativos e Python; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Calcular** médias condicionais $E(Y\mid X_i)$ a partir de uma tabela populacional.
2. **Explicar** o conceito de função de regressão populacional (FRP).
3. **Distinguir** linearidade nas variáveis de linearidade nos parâmetros.
4. **Interpretar** o termo de erro estocástico $u_i$ e as razões de sua existência.
5. **Diferenciar** FRP e função de regressão amostral (FRA); erro e resíduo; parâmetro e estimador.

## Pré-requisitos

valor esperado $E(Y)=\sum Y_j\,p(Y_j)$; probabilidade condicional; noção de amostra aleatória; Cap. 1 (média condicional).

## Hipóteses do modelo

- A função de regressão populacional (FRP) $E(Y\mid X_i)=\beta_1+\beta_2X_i$ é linear nos parâmetros.
- O erro $u_i=Y_i-E(Y\mid X_i)$ resume as influências omitidas e tem média condicional zero.

## Conceitos e equações principais

**População**

- FRP: $E(Y\mid X_i)=\beta_1+\beta_2X_i$, o lugar das médias condicionais.
- Forma estocástica: $Y_i=\beta_1+\beta_2X_i+u_i$, com $E(u_i\mid X_i)=0$.
- "Linear" $=$ linear nos **parâmetros**.
- O erro capta teoria incompleta, dados faltantes, aleatoriedade, *proxies* e forma funcional.

**Amostra**

- FRA: $\hat{Y}_i=\hat{\beta}_1+\hat{\beta}_2X_i$.
- $Y_i=\hat{Y}_i+\hat{u}_i$: resíduo estima o erro.
- Cada amostra produz uma FRA diferente.
- Estimador (regra) $\neq$ estimativa (número).

## Estrutura da aula (slides)

1. Um exemplo hipotético (2.1)
2. Função de regressão populacional (2.2)
3. O significado do termo linear (2.3)
4. Especificação estocástica e erro (2.4–2.5)
5. Função de regressão amostral (2.6)
6. Exemplos ilustrativos (2.7)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap02_aula.pdf](slides/cap02_aula.pdf) |
| Fonte LaTeX | [cap02_aula.tex](slides/cap02_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap02/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap02/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap02/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [mqo-ajuste](../../../laboratorios/modulos/mqo-ajuste/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Tabelas 2.1 e 2.2: médias e probabilidades condicionais.
- Equações (2.2.2), (2.4.2), (2.4.5), (2.6.1) e (2.6.2).
- Seção 2.5: as razões para o termo de erro.

**Exercícios do Cap. 2**

- 2.2 a 2.5: questões conceituais (FRP, FRA, erro, linearidade).
- 2.6 e 2.7: linearidade nos parâmetros e nas variáveis.

**Atividade com dados**

- Com microdados da PNAD Contínua (ou uma amostra fornecida no AVA), agrupe os trabalhadores por anos de estudo e calcule o rendimento médio de cada grupo com `groupby`. As médias condicionais parecem lineares?

**Próxima aula**

- Cap. 3: como obter $\hat{\beta}_1$ e $\hat{\beta}_2$ (mínimos quadrados ordinários) e por que esse método é bom.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 2.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
