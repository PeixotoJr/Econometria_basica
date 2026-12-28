# ECO-CH10 — Capítulo 10: Multicolinearidade: o que acontece se os regressores estiverem correlacionados?

**Parte 2 — Relaxamento das hipóteses do modelo clássico** · Seções do livro: 10.1 a 10.10 · Duração prevista: 2 horas

> **Pergunta-guia.** Renda e riqueza explicam juntas 96% do consumo, mas nenhuma é "significativa". Como isso é possível? O que fazer?

## Ementa

Natureza da multicolinearidade; Colinearidade perfeita e imperfeita; Consequências teóricas e práticas; Exemplo ilustrativo (consumo-renda-riqueza); Detecção: $R^2$, correlações, FIV, IC; Medidas corretivas e previsão; Síntese.

## Objetivos de aprendizagem

Ao final da aula, o estudante deverá ser capaz de:

1. **Definir** multicolinearidade perfeita e imperfeita.
2. **Explicar** por que o MQO continua MELNT, mas impreciso.
3. **Identificar** os sintomas práticos (ep altos, $t$ baixos com $F$ alto, instabilidade).
4. **Calcular** correlações, regressões auxiliares, FIV e índice de condição.
5. **Avaliar** medidas corretivas e seus custos (viés de especificação).

## Pré-requisitos

Cap. 7 ($\operatorname{var}(\hat{\beta}_2)=\sigma^2/[\sum x_{2i}^2(1-r_{23}^2)]$) e Cap. 8 (testes $t$ e $F$).

## Hipóteses do modelo

- Relaxa-se a ausência de multicolinearidade: colinearidade alta (não exata) mantém MQO como MELNT, mas infla variâncias.

## Conceitos e equações principais

**Conceitos**

- Perfeita: coeficientes indeterminados.
- Imperfeita: MQO MELNT, mas com variâncias grandes.
- É problema de **amostra**, de grau.
- Sintomas: $F$ alto e $t$ baixos, sinais trocados, instabilidade.

**Ferramentas e remédios**

- $\text{FIV}_j=1/(1-R_j^2)$; FIV $>10$ preocupa.
- $IC=\sqrt{\lambda_{\max}/\lambda_{\min}}$; $>30$ severo.
- Informação *a priori*, mais dados, transformações.
- Excluir variável relevante gera viés.
- Para prever, pode não ser grave.

## Estrutura da aula (slides)

1. Natureza da multicolinearidade (10.1–10.3)
2. Consequências (10.4–10.5)
3. Exemplo ilustrativo (10.6)
4. Detecção (10.7)
5. Medidas corretivas (10.8–10.9)

## Materiais

| Material | Acesso |
|---|---|
| Slides (PDF) | [cap10_aula.pdf](slides/cap10_aula.pdf) |
| Fonte LaTeX | [cap10_aula.tex](slides/cap10_aula.tex) |
| Notas de aula | em desenvolvimento |
| Script Python | [exemplo.py](../../../python/capitulos/cap10/exemplo.py) |
| Notebook | [exemplo.ipynb](../../../python/capitulos/cap10/exemplo.ipynb) · [Abrir no Colab](https://colab.research.google.com/github/PeixotoJr/Econometria_basica/blob/main/python/capitulos/cap10/exemplo.ipynb) |
| Exercícios | [exercicios](exercicios/README.md) |
| Laboratório interativo | [multicolinearidade](../../../laboratorios/modulos/multicolinearidade/index.html) |

## Roteiro de estudo

**Revisão no livro**

- Seções 10.4 e 10.5: consequências teóricas e práticas.
- Seção 10.6: Exemplo 10.1 e Figura 10.3.
- Seção 10.7: as sete regras de detecção.
- Seção 10.8: medidas corretivas e seus custos.

**Atividade com dados**

- Carregue `statsmodels.datasets.longley`, estime o modelo completo, calcule todos os FIV e o índice de condição, e proponha uma especificação mais parcimoniosa justificada pela teoria.

**Próxima aula**

- Cap. 11: heterocedasticidade, quando a variância do erro não é constante.

## Bibliografia

- GUJARATI, Damodar N.; PORTER, Dawn C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011. Capítulo 10.
- Bibliografia complementar: ver [docs/referencias.md](../../../docs/referencias.md).

---

*Arquivo gerado por `scripts/gerar_readmes.py` a partir de `aulas/capitulos.json`. Não edite à mão.*
