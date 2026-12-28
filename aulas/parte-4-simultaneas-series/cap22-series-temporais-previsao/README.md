# ECO-CH22 — Capítulo 22: Econometria de séries temporais: previsão

**Parte 4 — Equações simultâneas e econometria de séries temporais** · Seções do livro: 22.1 a 22.11 · Duração prevista: 2 horas

> **Pergunta-guia.** Como prever a inflação, as vendas ou a demanda de energia dos próximos meses usando apenas o passado da própria série (e de séries relacionadas)?

## Ementa

Abordagens de previsão; Processos AR, MA, ARMA e ARIMA; Metodologia Box-Jenkins: identificação, estimação, diagnóstico, previsão; Vetores autorregressivos (VAR); Volatilidade: ARCH e GARCH; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Comparar** as abordagens de previsão econômica.
2. **Identificar** modelos AR, MA e ARMA pela FAC e pela FACP.
3. **Aplicar** as quatro etapas de Box-Jenkins e produzir previsões com intervalos.
4. **Estimar** e **interpretar** um VAR (causalidade de Granger, resposta a impulso).
5. **Testar** e **interpretar** efeitos ARCH em séries financeiras.

## Pré-requisitos

Cap. 21 (estacionariedade, raiz unitária, correlograma, Ljung-Box), Cap. 12 (AR(1)), Cap. 17 (Granger), Cap. 13 (critérios de informação).

## Hipóteses do modelo

- Previsão com modelos ARIMA (Box-Jenkins), VAR e volatilidade ARCH/GARCH; séries estacionárias ou diferenciadas.

## Conceitos e equações principais

**ARIMA e Box-Jenkins**

- AR($p$), MA($q$), ARMA($p,q$), ARIMA($p,d,q$).
- Identificação: FAC e FACP (Tabela 22.1).
- Estimação, diagnóstico (Ljung-Box) e previsão.
- Previsões de séries estacionárias voltam à média; intervalos alargam.

**VAR e volatilidade**

- VAR: todas endógenas; MQO por equação; Granger e resposta a impulso.
- ARCH/GARCH: variância condicional variável no tempo.
- Teste ARCH: $nR^2$ da regressão de $\hat{u}_t^2$ em suas defasagens.

## Estrutura da aula (slides)

1. Abordagens de previsão (22.1)
2. Processos AR, MA, ARMA e ARIMA (22.2)
3. Metodologia Box-Jenkins (22.3–22.8)
4. Vetores autorregressivos (22.9)
5. Volatilidade: ARCH e GARCH (22.10–22.11)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap22_aula.pdf](slides/cap22_aula.pdf) |
| Fonte LaTeX | [cap22_aula.tex](slides/cap22_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap22/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap22/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap22/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [arima-previsao](../../../laboratorios/modulos/arima-previsao/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seções 22.2 e 22.3: processos e metodologia BJ.
- Seções 22.4 a 22.7: identificação, estimação, diagnóstico e previsão.
- Seção 22.9: VAR.
- Seção 22.10: ARCH e GARCH.

**Atividade final**

- Com o IPCA mensal (SGS/BCB), aplique Box-Jenkins, reserve os últimos 12 meses e compare a previsão do ARIMA com a de um VAR (IPCA e Selic) pelo EQM. Teste efeito ARCH nos retornos diários do Ibovespa.

**Fechamento do curso**

- Do modelo de duas variáveis à previsão: a econometria como ferramenta para quantificar, testar e prever.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 22.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
