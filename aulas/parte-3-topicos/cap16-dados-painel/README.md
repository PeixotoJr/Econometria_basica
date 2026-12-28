# ECO-CH16 — Capítulo 16: Modelos de regressão com dados em painel

**Parte 3 — Tópicos em econometria** · Seções do livro: 16.1 a 16.10 · Duração prevista: 2 horas

> **Pergunta-guia.** Empresas que investem mais lucram mais? Se cada empresa tem características próprias e não observadas, como separar o efeito do investimento dessas diferenças?

## Ementa

Por que dados em painel?; MQO empilhado; Efeitos fixos: MQVD e dentro do grupo; Efeitos aleatórios; EF $\times$ EA: teste de Hausman; Exemplos e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Descrever** as vantagens dos dados em painel e sua notação.
2. **Explicar** o viés do MQO empilhado com heterogeneidade não observada.
3. **Estimar** efeitos fixos por MQVD e pelo estimador dentro do grupo.
4. **Estimar** e **interpretar** o modelo de efeitos aleatórios.
5. **Escolher** entre EF e EA com o teste de Hausman.

## Pré-requisitos

Cap. 9 (dummies), Cap. 7 (viés de variável omitida), Caps. 11 e 12 (MQG).

## Hipóteses do modelo

- Efeito individual $\alpha_i$: fixo (correlacionado com $X$) ou aleatório (não correlacionado); teste de Hausman.

## Conceitos e equações principais

**Modelos**

- Empilhado: ignora a heterogeneidade; viesado se ela se correlaciona com $X$.
- EF (MQVD $\equiv$ dentro do grupo): elimina $\alpha_i$; robusto.
- EA: $w_{it}=\varepsilon_i+u_{it}$; MQG; eficiente se $\operatorname{cov}(\varepsilon_i,X)=0$.

**Escolha**

- Teste $F$: empilhado $\times$ EF.
- Hausman/Mundlak: EF $\times$ EA.
- EF não estima variáveis fixas no tempo.
- Use ep agrupados por unidade.

## Estrutura da aula (slides)

1. Por que dados em painel? (16.1–16.2)
2. MQO empilhado (16.3)
3. Efeitos fixos (16.4–16.5)
4. Efeitos aleatórios (16.6–16.7)
5. EF $\times$ EA (16.8–16.9)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap16_aula.pdf](slides/cap16_aula.pdf) |
| Fonte LaTeX | [cap16_aula.tex](slides/cap16_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap16/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap16/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap16/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [dados-painel](../../../laboratorios/modulos/dados-painel/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 16.1: vantagens dos dados em painel.
- Seções 16.3 a 16.5: empilhado, MQVD e DG (companhias aéreas).
- Seção 16.6: efeitos aleatórios.
- Seções 16.7 e 16.8: propriedades e escolha (Hausman).

**Atividade com dados**

- Com dados do IPECE (municípios do Ceará), monte um painel de PIB e receita tributária, estime empilhado, EF e EA e aplique Hausman. Interprete as diferenças.

**Próxima aula**

- Cap. 17: modelos dinâmicos (defasagens distribuídas e autorregressivos).

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 16.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
