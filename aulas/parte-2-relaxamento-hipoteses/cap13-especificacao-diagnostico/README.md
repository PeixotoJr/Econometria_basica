# ECO-CH13 — Capítulo 13: Modelagem econométrica: especificação de modelo e testes de diagnóstico

**Parte 2 — Relaxamento das hipóteses do modelo clássico** · Seções do livro: 13.1 a 13.13 · Duração prevista: 2 horas

> **Pergunta-guia.** Como saber se o modelo está "certo"? O que acontece quando omitimos uma variável, incluímos uma inútil ou medimos $X$ com erro?

## Ementa

Atributos de um bom modelo; Tipos e consequências dos erros de especificação; Testes: variáveis supérfluas, omitidas, RESET, ML; Erros de medida; Modelos não aninhados e teste $J$; Critérios de seleção; *Outliers*, influência e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Listar** os atributos de um bom modelo (Hendry e Richard).
2. **Explicar** as consequências de omitir variáveis relevantes e incluir irrelevantes.
3. **Aplicar** os testes RESET de Ramsey e do multiplicador de Lagrange.
4. **Analisar** o viés de atenuação causado por erros de medida em $X$.
5. **Comparar** modelos não aninhados (teste $J$) e usar critérios de informação.
6. **Identificar** observações atípicas e influentes.

## Pré-requisitos

Caps. 7 e 8 (viés de omissão, testes $F$, RV/Wald/ML) e Caps. 11 e 12 (diagnóstico de resíduos).

## Hipóteses do modelo

- Relaxa-se a hipótese de modelo corretamente especificado: variáveis omitidas, irrelevantes, forma funcional e erros de medida.

## Conceitos e equações principais

**Erros e consequências**

- Omitir relevante: viés e inconsistência.
- Incluir irrelevante: ineficiência.
- Erro em $Y$: imprecisão; em $X$: atenuação.
- Forma do erro importa (aditivo $\times$ multiplicativo).

**Ferramentas**

- Resíduos, $d$, RESET, ML ($nR^2$).
- Não aninhados: teste $J$, $F$ abrangente.
- Seleção: $\bar{R}^2$, CIA, CIS, $C_p$.
- Alavancagem, Cook, resíduos studentizados.

## Estrutura da aula (slides)

1. Critérios e tipos de erro (13.1–13.2)
2. Consequências (13.3)
3. Testes de especificação (13.4)
4. Erros de medida (13.5–13.6)
5. Modelos não aninhados (13.7–13.8)
6. Critérios de seleção (13.9)
7. *Outliers* e tópicos adicionais (13.10–13.13)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap13_aula.pdf](slides/cap13_aula.pdf) |
| Fonte LaTeX | [cap13_aula.tex](slides/cap13_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap13/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap13/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap13/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [vies-omissao](../../../laboratorios/modulos/vies-omissao/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 13.1: atributos de Hendry e Richard.
- Seção 13.3: consequências de omitir e incluir.
- Seção 13.4: RESET e ML.
- Seção 13.5: erros de medida.
- Seções 13.8 e 13.9: teste $J$ e critérios.

**Atividade com dados**

- Com microdados (PNAD), compare três especificações para $\ln$ rendimento (linear em idade, quadrática, com dummies de faixas). Use RESET, AIC e BIC e identifique as observações mais influentes.

**Próxima aula**

- Cap. 14: modelos de regressão não linear.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 13.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
