# ECO-CH09 — Variáveis binárias: ANOVA, ANCOVA, interação, sazonalidade e segmentos

**Problema econômico.** O salário médio difere entre regiões? Há diferença salarial
entre homens e mulheres com a mesma escolaridade? As vendas têm sazonalidade? A
comissão muda de inclinação acima de uma meta?

**Modelo.** $Y_i=\beta_1+\beta_2D_{2i}+\beta_3D_{3i}+u_i$ (ANOVA);
$\ln w_i=\beta_1+\beta_2D_i+\beta_3X_i+\beta_4D_iX_i+u_i$ (ANCOVA com interação);
dummies trimestrais com tendência; regressão segmentada
$Y=\beta_1+\beta_2X+\beta_3(X-X^*)D$ (Gujarati, Seções 9.1 a 9.10).

**Hipóteses.** MCRL; $m-1$ dummies para $m$ categorias quando há intercepto.

**Dados.** Didáticos: `salario_regiao`, `salario_genero` (semente 9),
`vendas_trimestrais`, `comissao_vendas` (semente 9).

**Limitações.** Diferença salarial "controlada" por escolaridade não prova
discriminação: ocupação, experiência e outras variáveis estão omitidas.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap09/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== ANOVA: salário por região (referência: NE) ==
NE = 3,250; S - NE = 0,450; SE - NE = 1,050; F = 16,93

== ANCOVA com interação (ln salário) ==
educ = 0,1028; fem = -0,0681 (t = -2,81); efeito % = -6,6%
interação educ:fem = 0,0163 (p = 0,095)

== Sazonalidade trimestral ==
V = 50,49 + 1,04 t + 5,46 D2 + 7,68 D3 + 21,14 D4; R² = 0,997
F das dummies = 829,9 (crítico 3,59); previsões t=17: 68,1, t=20: 92,4

== Regressão segmentada (meta = 10) ==
inclinação abaixo da meta 0,504; acima 1,093

== Interpretação ==
Com a mesma escolaridade, mulheres ganham 6,6% menos nesta amostra didática.
As dummies trimestrais são conjuntamente significantes: há sazonalidade.
```

## Relação com a aula

- Capítulo: [ECO-CH09 — Modelos de regressão com variáveis binárias (dummies)](../../../aulas/parte-1-equacao-unica/cap09-variaveis-binarias/README.md)
- Slides: [cap09_aula.pdf](../../../aulas/parte-1-equacao-unica/cap09-variaveis-binarias/slides/cap09_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 9.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
