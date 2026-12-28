# ECO-CH20 — Capítulo 20: Métodos de equações simultâneas

**Parte 4 — Equações simultâneas e econometria de séries temporais** · Seções do livro: 20.1 a 20.6 · Duração prevista: 2 horas

> **Pergunta-guia.** Sabemos que MQO é inconsistente na oferta e na demanda, e que as equações estão identificadas. Como, então, **estimar** seus parâmetros?

## Ementa

Abordagens de estimação; Modelos recursivos e MQO; Mínimos quadrados indiretos (MQI); Mínimos quadrados em dois estágios (MQ2E); Exemplos numéricos e Python; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Distinguir** métodos de equação única e de sistema.
2. **Reconhecer** modelos recursivos em que MQO é adequado.
3. **Aplicar** MQI a equações exatamente identificadas.
4. **Aplicar** MQ2E a equações exatas e superidentificadas, com erros padrão corretos.
5. **Avaliar** a qualidade dos instrumentos e testar restrições de sobreidentificação.

## Pré-requisitos

Caps. 18 e 19 (viés de simultaneidade, forma reduzida, identificação); Cap. 17 (variáveis instrumentais).

## Hipóteses do modelo

- Equações exatamente identificadas: MQI; sobreidentificadas: MQ2E (variáveis instrumentais).

## Conceitos e equações principais

**Métodos**

- Recursivo com erros independentes: MQO.
- MQI: forma reduzida $\to$ estrutura; só identificação exata.
- MQ2E: 1º estágio com todas as predeterminadas; 2º com $\hat{Y}$.
- MQ2E $=$ MQI na identificação exata.

**Cuidados**

- Ep do 2º estágio "à mão" estão errados.
- Instrumentos devem ser relevantes ($F>10$) e exógenos.
- Sargan testa a sobreidentificação.
- Propriedades válidas em amostras grandes.

## Estrutura da aula (slides)

1. Abordagens e modelos recursivos (20.1–20.2)
2. Mínimos quadrados indiretos (20.3)
3. Mínimos quadrados em dois estágios (20.4–20.5)
4. Exemplos do livro (20.5–20.6)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap20_aula.pdf](slides/cap20_aula.pdf) |
| Fonte LaTeX | [cap20_aula.tex](slides/cap20_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap20/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap20/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap20/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [simultaneidade](../../../laboratorios/modulos/simultaneidade/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seção 20.2: modelos recursivos.
- Seção 20.3: MQI.
- Seções 20.4 e 20.5: MQ2E e exemplo numérico.
- Seção 20.6: exemplos ilustrativos.

**Atividade com dados**

- Estime a demanda por gasolina no Brasil usando o preço do petróleo (Brent) como instrumento para o preço da gasolina. Compare MQO e MQ2E e verifique o $F$ do 1º estágio.

**Próxima aula**

- Cap. 21: séries temporais: estacionariedade, raiz unitária e cointegração.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 20.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
