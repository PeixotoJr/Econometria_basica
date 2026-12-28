# ECO-CH21 — Capítulo 21: Econometria de séries temporais: alguns conceitos básicos

**Parte 4 — Equações simultâneas e econometria de séries temporais** · Seções do livro: 21.1 a 21.12 · Duração prevista: 2 horas

> **Pergunta-guia.** Duas séries que crescem com o tempo dão regressões com $R^2$ altíssimo. Quando essa relação é real e quando é **espúria**?

## Ementa

Séries econômicas e conceitos-chave; Processos estacionários e passeio aleatório; TE $\times$ DE; séries integradas; Regressão espúria; Correlograma e teste de raiz unitária; Transformações e cointegração; Mecanismo de correção de erro e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Definir** estacionariedade fraca e ruído branco.
2. **Distinguir** passeio aleatório, tendência estacionária e diferença estacionária.
3. **Reconhecer** regressões espúrias.
4. **Aplicar** correlograma, $Q$ de Ljung-Box e testes Dickey-Fuller (DF/DFA).
5. **Testar** cointegração (Engle-Granger) e **estimar** um MCE.

## Pré-requisitos

Cap. 12 (AR(1), $d$ de Durbin-Watson), Cap. 6 (modelos log-lin de tendência), Cap. 17 (defasagens).

## Hipóteses do modelo

- Estacionariedade fraca; raiz unitária, regressão espúria e cointegração.

## Conceitos e equações principais

**Conceitos**

- Estacionariedade: média, variância e covariâncias estáveis.
- Passeio aleatório: raiz unitária, $\operatorname{var}=t\sigma^2$, choques permanentes.
- TE (remover tendência) $\times$ DE (diferenciar).
- $I(d)$: número de diferenças até a estacionariedade.
- Regressão espúria: $R^2>d$.

**Ferramentas**

- Correlograma e Ljung-Box.
- DF/DFA com estatística $\tau$ e críticos próprios.
- Engle-Granger nos resíduos.
- MCE: curto prazo e velocidade de ajuste.

## Estrutura da aula (slides)

1. Séries e conceitos-chave (21.1–21.3)
2. Passeio aleatório e raiz unitária (21.3–21.6)
3. Regressão espúria (21.7)
4. Testes de estacionariedade (21.8–21.9)
5. Transformação e cointegração (21.10–21.12)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap21_aula.pdf](slides/cap21_aula.pdf) |
| Fonte LaTeX | [cap21_aula.tex](slides/cap21_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap21/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap21/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap21/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [raiz-unitaria-espuria](../../../laboratorios/modulos/raiz-unitaria-espuria/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seções 21.3 a 21.6: processos estocásticos e integração.
- Seção 21.7: regressão espúria.
- Seções 21.8 e 21.9: correlograma, DF e DFA.
- Seção 21.11: cointegração e MCE.

**Atividade com dados**

- Com o SGS/BCB, teste raiz unitária na Selic e no IPCA acumulado em 12 meses. Teste a cointegração entre consumo das famílias e PIB (IBGE) e estime o MCE.

**Próxima aula**

- Cap. 22: previsão com ARIMA (Box-Jenkins), VAR e ARCH/GARCH.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 21.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
