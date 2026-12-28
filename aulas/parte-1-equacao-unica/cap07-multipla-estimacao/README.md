# ECO-CH07 — Capítulo 7: Análise de regressão múltipla: o problema da estimação

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 7.1 a 7.11 · Duração prevista: 2 horas

> **Pergunta-guia.** Qual o retorno de um ano de estudo **mantida constante** a experiência profissional? Por que a resposta difere da regressão simples?

## Ementa

Modelo de três variáveis e hipóteses; Coeficientes parciais (*ceteris paribus*); Estimação por MQO e variâncias; $R^2$, $\bar{R}^2$ e viés de especificação; Cobb-Douglas e regressão polinomial; Correlação parcial; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Formular** um modelo de regressão múltipla e suas hipóteses.
2. **Interpretar** coeficientes parciais como efeitos *ceteris paribus*.
3. **Calcular** $\hat{\beta}_2$, $\hat{\beta}_3$, seus erros padrão, $R^2$ e $\bar{R}^2$.
4. **Explicar** o viés de variável omitida.
5. **Estimar** e **interpretar** Cobb-Douglas (retornos de escala) e modelos polinomiais.
6. **Distinguir** correlação simples de correlação parcial.

## Pré-requisitos

Caps. 3 e 6 (MQO, $r^2$, log-log); sistemas lineares $2\times2$; derivadas parciais.

## Hipóteses do modelo

- MCRL com $k$ regressores: ausência de colinearidade exata entre os $X$.
- Coeficientes parciais medem efeitos *ceteris paribus*.

## Conceitos e equações principais

**Estimação**

- Coeficiente parcial: efeito *ceteris paribus* (Frisch-Waugh).
- $\operatorname{var}(\hat{\beta}_2)=\sigma^2/[\sum x_{2i}^2(1-r_{23}^2)]$.
- $\hat{\sigma}^2=\sum\hat{u}_i^2/(n-k)$.
- Omitir variável relevante e correlacionada vicia os coeficientes.

**Ajuste e formas**

- $R^2$ não cai com novos regressores; use $\bar{R}^2$ com cautela.
- Cobb-Douglas: elasticidades parciais; soma $=$ retornos de escala.
- Polinômios: curvatura, ainda linear nos parâmetros.
- Correlação parcial $\neq$ correlação simples.

## Estrutura da aula (slides)

1. Modelo de três variáveis (7.1–7.3)
2. Estimação por MQO (7.4)
3. $R^2$, viés de especificação e $\bar{R}^2$ (7.5–7.8)
4. Cobb-Douglas e polinômios (7.9–7.10)
5. Correlação parcial (7.11)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap07_aula.pdf](slides/cap07_aula.pdf) |
| Fonte LaTeX | [cap07_aula.tex](slides/cap07_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap07/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap07/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap07/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [regressao-multipla](../../../laboratorios/modulos/regressao-multipla/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 7.3: significado dos coeficientes parciais.
- Seção 7.4: Equações (7.4.7), (7.4.8), (7.4.12) e (7.4.15).
- Seções 7.6 e 7.7: Exemplo 7.1 e viés de especificação.
- Seção 7.8: $\bar{R}^2$ e suas advertências.
- Seções 7.9 a 7.11.

**Atividade com dados**

- Com microdados da PNAD Contínua, estime $\ln(\text{rendimento})$ em anos de estudo e idade (*proxy* de experiência). Compare com a regressão só com estudo e explique a diferença usando a fórmula do viés.

**Próxima aula**

- Cap. 8: testes $t$ e $F$ na regressão múltipla, restrições lineares e teste de Chow.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 7.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
