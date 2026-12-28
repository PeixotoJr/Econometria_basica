# ECO-CH04 — Capítulo 4: Modelo clássico de regressão linear normal (MCRLN)

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 4.1 a 4.4 e Apêndice 4A (máxima verossimilhança) · Duração prevista: 2 horas

> **Pergunta-guia.** Estimamos $\hat{\beta}_2 = 0{,}7241$. Com que **probabilidade** uma estimativa assim apareceria se o verdadeiro $\beta_2$ fosse, digamos, 0,60?

## Ementa

Da estimação à inferência; Distribuição dos erros; A hipótese de normalidade; Propriedades do MQO sob normalidade; Máxima verossimilhança; MQO $\times$ MV e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Explicar** por que a distribuição dos erros determina a distribuição de $\hat{\beta}_1$ e $\hat{\beta}_2$.
2. **Justificar** a hipótese de normalidade pelo teorema central do limite.
3. **Enunciar** as distribuições de $\hat{\beta}_2$ (normal) e de $(n-2)\hat{\sigma}^2/\sigma^2$ (qui-quadrado).
4. **Calcular** probabilidades com a padronização $Z$ e com a distribuição $\chi^2$.
5. **Derivar** os estimadores de máxima verossimilhança e **comparar** com o MQO.

## Pré-requisitos

Cap. 3 (estimadores de MQO, variâncias, $\hat{\sigma}^2$); distribuição normal e padronização; logaritmo e derivadas; noção de independência.

## Hipóteses do modelo

- Às hipóteses do MCRL soma-se a normalidade: $u_i\sim N(0,\sigma^2)$.
- Com normalidade, os estimadores de MQO coincidem com os de máxima verossimilhança para $\beta$.

## Conceitos e equações principais

**MCRLN**

- Hipótese adicional: $u_i\sim\text{NID}(0,\sigma^2)$.
- Justificada pelo TCL; testável (Jarque-Bera).
- $\hat{\beta}_2\sim N(\beta_2,\sigma^2/\sum x_i^2)$.
- $(n-2)\hat{\sigma}^2/\sigma^2\sim\chi^2_{n-2}$, independente de $\hat{\beta}$.
- MQO passa a ser o melhor entre **todos** os não viesados.

**Máxima verossimilhança**

- Escolhe os parâmetros que tornam a amostra mais provável.
- Sob normalidade: $\tilde{\beta}=\hat{\beta}$.
- $\tilde{\sigma}^2=\sum\hat{u}_i^2/n$: viesado, mas consistente.

## Estrutura da aula (slides)

1. Da estimação à inferência
2. Distribuição dos erros (4.1)
3. A hipótese de normalidade (4.2)
4. Propriedades sob normalidade (4.3)
5. Máxima verossimilhança (4.4)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap04_aula.pdf](slides/cap04_aula.pdf) |
| Fonte LaTeX | [cap04_aula.tex](slides/cap04_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap04/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap04/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap04/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [distribuicao-amostral](../../../laboratorios/modulos/distribuicao-amostral/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 4.2: justificativas da normalidade.
- Seção 4.3: propriedades e Equações (4.3.3) a (4.3.9).
- Apêndice 4A: derivação da MV e exemplo de alimentação na Índia (4A.2).

**Exercícios do Apêndice 4A**

- 4.1: independência $\times$ correlação zero.
- 4.2: condições de segunda ordem da MV.
- 4.3: MV para a distribuição exponencial.

**Atividade com dados**

- Refaça a simulação do TCL somando 2, 5 e 30 choques exponenciais. A partir de quantos choques a soma parece normal? Faça histogramas com `matplotlib`.

**Próxima aula**

- Cap. 5: intervalos de confiança, testes $t$, $F$ e $\chi^2$, previsão e avaliação dos resultados.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 4.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
