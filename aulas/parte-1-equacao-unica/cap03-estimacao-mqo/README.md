# ECO-CH03 — Capítulo 3: Modelo de regressão de duas variáveis: o problema da estimação

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 3.1 a 3.8 · Duração prevista: 2 horas

> **Pergunta-guia.** Dada uma amostra, **qual** reta usar para estimar a FRP? E por que essa reta é a "melhor"?

## Ementa

Motivação: retorno da educação; Mínimos quadrados ordinários; Hipóteses do modelo clássico; Precisão e erros padrão; Teorema de Gauss-Markov; Coeficiente de determinação; Exemplo numérico completo; Monte Carlo e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Derivar** os estimadores de MQO a partir da minimização de $\sum\hat{u}_i^2$.
2. **Calcular** $\hat{\beta}_1$, $\hat{\beta}_2$, seus erros padrão, $\hat{\sigma}^2$ e $r^2$ à mão e em Python.
3. **Enunciar** as hipóteses do modelo clássico de regressão linear (MCRL).
4. **Explicar** o teorema de Gauss-Markov (MQO é MELNT/BLUE).
5. **Interpretar** coeficientes e $r^2$ sem confundir ajuste com causalidade.

## Pré-requisitos

Cap. 2 (FRP, FRA, erro e resíduo); derivadas parciais e condição de mínimo; somatórios; variância de combinações lineares, $\operatorname{var}(\sum k_iY_i)=\sum k_i^2\operatorname{var}(Y_i)$ se independentes.

## Hipóteses do modelo

- Hipóteses do MCRL: linearidade nos parâmetros; $X$ fixo ou independente de $u$; $E(u_i\mid X_i)=0$; homocedasticidade; ausência de autocorrelação; $n>k$; variabilidade em $X$.
- Sob essas hipóteses, MQO é MELNT (BLUE) — teorema de Gauss-Markov.

## Conceitos e equações principais

**Fórmulas centrais**

$$
\hat{\beta}_2=\frac{\sum x_iy_i}{\sum x_i^2},\quad \hat{\beta}_1=\bar{Y}-\hat{\beta}_2\bar{X}
$$

$$
\operatorname{var}(\hat{\beta}_2)=\frac{\sigma^2}{\sum x_i^2},\quad \hat{\sigma}^2=\frac{\sum\hat{u}_i^2}{n-2}
$$

$$
\text{SQT}=\text{SQE}+\text{SQR},\quad r^2=\frac{\text{SQE}}{\text{SQT}}
$$


**Ideias**

- MQO minimiza a soma dos quadrados dos resíduos.
- As propriedades numéricas valem sempre; as estatísticas dependem das hipóteses do MCRL.
- Gauss-Markov: MQO é MELNT (BLUE).
- $r^2$ mede ajuste, não causalidade.

## Estrutura da aula (slides)

1. Motivação
2. Mínimos quadrados ordinários (3.1)
3. O modelo clássico (3.2)
4. Precisão dos estimadores (3.3)
5. Gauss-Markov (3.4)
6. Coeficiente de determinação (3.5)
7. Exemplo numérico (3.6–3.7)
8. Experimento de Monte Carlo (3.8)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap03_aula.pdf](slides/cap03_aula.pdf) |
| Fonte LaTeX | [cap03_aula.tex](slides/cap03_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap03/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap03/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap03/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [mqo-ajuste](../../../laboratorios/modulos/mqo-ajuste/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 3.1: derivação das equações normais.
- Seção 3.2: as hipóteses do MCRL (Tabela 3.4 como lista de verificação).
- Seções 3.3 a 3.5: variâncias, Gauss-Markov e $r^2$.

**Exercícios do Cap. 3**

- 3.18: notas de dez estudantes (Tabela 3.5).
- 3.24: verificar a Equação (3.7.1) com a Tabela I.1.
- 3.27: estudo de Monte Carlo para sala de aula.

**Atividade com dados**

- Estime a relação entre consumo das famílias e PIB do Brasil (Contas Nacionais, IBGE, valores reais). Compare a PMgC estimada com a do livro (0,72) e discuta o $r^2$.

**Próxima aula**

- Cap. 4: hipótese de normalidade do erro e o método de máxima verossimilhança.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 3.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
