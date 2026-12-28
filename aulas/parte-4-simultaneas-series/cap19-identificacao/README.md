# ECO-CH19 — Capítulo 19: O problema da identificação

**Parte 4 — Equações simultâneas e econometria de séries temporais** · Seções do livro: 19.1 a 19.5 · Duração prevista: 2 horas

> **Pergunta-guia.** Observamos apenas preços e quantidades de equilíbrio. Com esses pontos, conseguimos estimar a curva de **demanda**, a de **oferta**, ambas ou nenhuma?

## Ementa

Notação e definições; Subidentificação; Identificação exata e superidentificação; Condições de ordem e de posto; Teste de simultaneidade (Hausman); Teste de exogeneidade e síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Explicar** o problema da identificação a partir da forma reduzida.
2. **Classificar** equações em subidentificadas, exatamente identificadas e superidentificadas.
3. **Aplicar** as condições de ordem e de posto.
4. **Conduzir** o teste de Hausman para simultaneidade.
5. **Testar** a exogeneidade de um regressor.

## Pré-requisitos

Cap. 18 (forma estrutural e reduzida, viés de simultaneidade); determinantes e posto de matrizes $2\times2$.

## Hipóteses do modelo

- Condições de ordem e de posto para a identificação de cada equação estrutural.

## Conceitos e equações principais

**Identificação**

- Recuperar parâmetros estruturais a partir da forma reduzida.
- Subidentificada, exata, superidentificada.
- Deslocador de uma curva identifica a **outra**.

**Regras e testes**

- Ordem: $K-k\ge m-1$ (necessária).
- Posto: determinante $(M-1)$ não nulo (necessária e suficiente).
- Hausman: resíduo da forma reduzida na equação estrutural.
- Exogeneidade testada da mesma forma.

## Estrutura da aula (slides)

1. Notação e definições (19.1)
2. Subidentificação (19.2)
3. Identificação exata e superidentificação (19.2)
4. Regras de identificação (19.3)
5. Testes de simultaneidade e exogeneidade (19.4–19.5)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap19_aula.pdf](slides/cap19_aula.pdf) |
| Fonte LaTeX | [cap19_aula.tex](slides/cap19_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap19/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap19/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap19/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [simultaneidade](../../../laboratorios/modulos/simultaneidade/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 19.2: os exemplos de subidentificação, identificação exata e superidentificação.
- Seção 19.3: condições de ordem e de posto e os princípios gerais.
- Seções 19.4 e 19.5: testes de Hausman e de exogeneidade.

**Atividade**

- Escreva um modelo de oferta e demanda de um produto agrícola do Ceará (ex.: caju). Proponha deslocadores para cada curva, verifique ordem e posto e discuta se eles são realmente exógenos.

**Próxima aula**

- Cap. 20: métodos de equações simultâneas (MQI e MQ2E).

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 19.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
