# ECO-CH01 — Capítulo 1: A natureza da análise de regressão

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 1.1 a 1.7, com a metodologia da econometria da Introdução (I.3) como motivação · Duração prevista: 2 horas

> **Pergunta-guia.** Quando a renda de uma família aumenta R&#36; 100, **em média**, quanto aumenta o seu consumo? E como medir isso com dados?

## Ementa

Motivação e metodologia; Origem e sentido moderno da regressão; Estatística $\times$ determinística; Regressão $\times$ causação; Regressão $\times$ correlação; Terminologia e notação; Natureza e fontes dos dados; Síntese e roteiro de estudo.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Explicar** o que é análise de regressão e o conceito de média condicional $E(Y\mid X)$.
2. **Diferenciar** relações estatísticas de relações determinísticas.
3. **Distinguir** regressão, correlação e causação.
4. **Calcular** e **interpretar** o coeficiente de correlação $r$.
5. **Identificar** variável dependente e variáveis explicativas em um problema econômico.
6. **Classificar** dados (série temporal, corte transversal, painel) e escalas de medida.

## Pré-requisitos

Média, variância e desvio padrão; Covariância entre duas variáveis; Ideia de variável aleatória e de distribuição de probabilidade; Valor esperado: $E(Y)$ como média populacional; Equação da reta: $Y = a + bX$; Inclinação como taxa de variação $\Delta Y/\Delta X$; Somatório: $\sum_{i=1}^{n} X_i$; Notação de desvios: $x_i = X_i - \bar{X}$.

## Hipóteses do modelo

- A regressão estuda a dependência estatística de $Y$ em relação a $X$, não a causalidade em si.
- Regressores são tratados como fixos em amostras repetidas (abordagem do livro).

## Conceitos e equações principais

**Conceitos**

- Regressão: dependência da **média** de $Y$ em relação a $X$, $E(Y\mid X_i)=f(X_i)$.
- Relações econômicas são **estatísticas**, não determinísticas.
- Associação estatística **não** prova causalidade; a direção causal vem da teoria.
- Correlação: simétrica e linear; regressão: assimétrica.

**Ferramentas**

$$
r = \frac{\sum x_iy_i}{\sqrt{\sum x_i^2\sum y_i^2}}, \quad -1\le r\le 1
$$

$$
b_{YX}\cdot b_{XY} = r^2
$$


**Dados**

- Séries temporais, corte transversal e painel; escalas de razão, intervalo, ordinal e nominal; qualidade dos dados limita as conclusões.

## Estrutura da aula (slides)

1. Motivação
2. O que é regressão
3. Estatística $\times$ determinística
4. Regressão $\times$ causação
5. Regressão $\times$ correlação
6. Terminologia e notação
7. Natureza dos dados
8. Aplicação

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap01_aula.pdf](slides/cap01_aula.pdf) |
| Fonte LaTeX | [cap01_aula.tex](slides/cap01_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap01/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap01/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap01/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | não previsto |

## Roteiro de estudo

**Revisão no livro**

- Introdução, I.3: as 8 etapas da metodologia econométrica.
- Seções 1.2 a 1.5: média condicional, regressão $\times$ causação e correlação.
- Seção 1.7: tipos, fontes e precisão dos dados.

**Exercícios do Cap. 1**

- 1.1 e 1.2: inflação a partir de índices de preços.
- 1.5: formular um modelo econômico de atividades criminosas.

**Atividade com dados**

- Baixe do Ipeadata ou do SGS/BCB duas séries (ex.: renda e vendas no varejo).
- Faça o gráfico de dispersão e calcule $r$ em Python.
- Responda: a associação observada pode ser lida como causal? Por quê?

**Próxima aula**

- Cap. 2: função de regressão populacional, termo de erro e função de regressão amostral.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 1.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
