# ECO-CH08 — Capítulo 8: Análise de regressão múltipla: o problema da inferência

**Parte 1 — Modelos de regressão com equação única** · Seções do livro: 8.1 a 8.10 · Duração prevista: 2 horas

> **Pergunta-guia.** Escolaridade e experiência, **juntas**, explicam o salário? Uma firma opera com retornos constantes de escala? A relação mudou entre dois períodos?

## Ementa

Testes individuais ($t$); Significância geral ($F$) e contribuição incremental; Igualdade de coeficientes; Mínimos quadrados restritos; Teste de Chow; Previsão, RV-Wald-ML e forma funcional (MWD); Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Testar** coeficientes individuais com $t$ e construir ICs com $n-k$ gl.
2. **Testar** a significância conjunta com $F$ e a contribuição incremental de regressores.
3. **Testar** a igualdade de dois coeficientes usando a covariância estimada.
4. **Aplicar** mínimos quadrados restritos (ex.: retornos constantes de escala).
5. **Conduzir** o teste de Chow de estabilidade estrutural.
6. **Escolher** entre modelos linear e log-linear (teste MWD).

## Pré-requisitos

Cap. 5 (testes $t$, $F$ e $\chi^2$) e Cap. 7 (regressão múltipla, $R^2$, Cobb-Douglas).

## Hipóteses do modelo

- MCRLN com $k$ regressores; testes $t$ individuais e $F$ conjuntos.
- Restrições lineares testadas por MQR (mínimos quadrados restritos).

## Conceitos e equações principais

**Estatísticas**

$$
t = \frac{\hat{\beta}_j-\beta_j^{*}}{\operatorname{ep}(\hat{\beta}_j)}\sim t_{n-k}
$$

$$
F = \frac{R^2/(k-1)}{(1-R^2)/(n-k)}
$$

$$
F = \frac{(\text{SQR}_R-\text{SQR}_{NR})/m}{\text{SQR}_{NR}/(n-k)}
$$


**Ideias**

- Testes individuais $\neq$ teste conjunto.
- Para igualdade de coeficientes, use a covariância.
- MQ restritos testam restrições da teoria.
- Chow testa estabilidade, supondo variâncias iguais.
- RV, Wald e ML: equivalentes em amostras grandes.
- MWD: linear $\times$ log-linear.

## Estrutura da aula (slides)

1. Normalidade e tipos de teste (8.1–8.2)
2. Coeficientes individuais (8.3)
3. Significância geral (8.4)
4. Igualdade de coeficientes (8.5)
5. Mínimos quadrados restritos (8.6)
6. Estabilidade estrutural: Chow (8.7)
7. Previsão, RV-W-ML e MWD (8.8–8.10)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap08_aula.pdf](slides/cap08_aula.pdf) |
| Fonte LaTeX | [cap08_aula.tex](slides/cap08_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap08/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap08/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap08/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [regressao-multipla](../../../laboratorios/modulos/regressao-multipla/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 8.4: teste $F$, relação com $R^2$ e contribuição incremental.
- Seção 8.6: mínimos quadrados restritos.
- Seção 8.7: teste de Chow e suas hipóteses.
- Seção 8.10: teste MWD.

**Atividade com dados**

- Com a série de consumo e renda do Brasil (IBGE), aplique o teste de Chow com quebra em 2015 (recessão). Discuta se a hipótese de variâncias iguais é plausível.

**Próxima aula**

- Cap. 9: variáveis binárias (dummies), ANOVA, ANCOVA, interação e sazonalidade.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 8.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
