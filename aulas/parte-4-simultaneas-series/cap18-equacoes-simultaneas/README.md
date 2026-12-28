# ECO-CH18 — Capítulo 18: Modelos de equações simultâneas

**Parte 4 — Equações simultâneas e econometria de séries temporais** · Seções do livro: 18.1 a 18.4 · Duração prevista: 2 horas

> **Pergunta-guia.** Na função consumo, a renda afeta o consumo, mas o consumo também compõe a renda. Regredir $C$ em $Y$ por MQO dá a propensão marginal a consumir correta?

## Ementa

Natureza dos modelos simultâneos; Variáveis endógenas e predeterminadas; Forma estrutural e forma reduzida; Exemplos clássicos; O viés de simultaneidade; Exemplo numérico e simulação; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Reconhecer** relações de causalidade em duas vias.
2. **Classificar** variáveis em endógenas, exógenas e predeterminadas.
3. **Derivar** a forma reduzida a partir da forma estrutural.
4. **Demonstrar** por que MQO é viesado e inconsistente em equações simultâneas.
5. **Calcular** o limite em probabilidade do estimador de MQO.

## Pré-requisitos

Cap. 3 (hipótese de $X$ não correlacionado com $u$), Cap. 13 (regressores estocásticos), noção de limite em probabilidade e consistência.

## Hipóteses do modelo

- Regressores endógenos correlacionados com o erro: MQO viesado e inconsistente.

## Conceitos e equações principais

**Conceitos**

- Causalidade em duas vias: endógenas determinadas juntas.
- Endógenas $\times$ predeterminadas (exógenas e endógenas defasadas).
- Forma estrutural (teoria) $\times$ forma reduzida (multiplicadores).

**Viés de simultaneidade**

- $\operatorname{cov}(Y_t,u_t)=\sigma^2/(1-\beta_1)\neq0$.
- $\operatorname{plim}\hat{\beta}_1=\beta_1+\frac{1}{1-\beta_1}\frac{\sigma^2}{\sigma_Y^2}$.
- Viés e inconsistência: mais dados não ajudam.
- Forma reduzida por MQO é consistente.

## Estrutura da aula (slides)

1. Natureza dos modelos (18.1)
2. Exemplos (18.2)
3. O viés de simultaneidade (18.3)
4. Exemplo numérico (18.4)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap18_aula.pdf](slides/cap18_aula.pdf) |
| Fonte LaTeX | [cap18_aula.tex](slides/cap18_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap18/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap18/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap18/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [simultaneidade](../../../laboratorios/modulos/simultaneidade/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 18.1: definições.
- Seção 18.2: Exemplos 18.1 a 18.6 (inclui o modelo de Klein I).
- Seção 18.3: derivação de (18.3.5) e (18.3.10).
- Seção 18.4: exemplo numérico.

**Atividade com dados**

- Com consumo das famílias e PIB do Brasil (IBGE), estime a função consumo por MQO e a forma reduzida usando investimento + gastos do governo + exportações líquidas como exógenas. Compare as PMgC.

**Próxima aula**

- Cap. 19: o problema da identificação.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 18.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
