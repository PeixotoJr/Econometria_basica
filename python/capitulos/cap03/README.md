# ECO-CH03 — MQO: salário e escolaridade

**Problema econômico.** Quanto vale, em salário-hora, um ano a mais de estudo?

**Modelo.** $Y_i=\beta_1+\beta_2X_i+u_i$, com $Y$ = salário-hora médio (US\$) e
$X$ = anos de estudo. Estimadores de MQO: $\hat\beta_2=\sum x_iy_i/\sum x_i^2$,
$\hat\beta_1=\bar Y-\hat\beta_2\bar X$; $\hat\sigma^2=\sum\hat u_i^2/(n-2)$
(Gujarati, Seções 3.1 a 3.6).

**Hipóteses.** As sete hipóteses do MCRL (Seção 3.2); sob elas, MQO é MELNT
(teorema de Gauss-Markov). A simulação de Monte Carlo compara MQO com um
estimador linear não viesado alternativo (inclinação entre os extremos).

**Dados.** `dados/livro/tabela_3_2_salario_educacao.csv` (Tabela 3.2 do livro, $n=13$).

**Limitações.** Dados agregados (médias por escolaridade): o $r^2$ alto não se
repete em microdados. Experiência, sexo e região ficaram de fora (Caps. 7 e 13);
o coeficiente mede associação, não efeito causal.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap03/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Somas ==
média de Y: 8,6747
soma x*y: 131,7856
soma x²: 182

== Regressão por MQO ==
Ŷ = -0,0145 + 0,7241 X
ep: (0,8746) (0,0696)
r²: 0,9078
SQR: 9,6928
SQT: 105,1183
sigma² estimado: 0,8812
Fórmulas do livro e statsmodels coincidem (tolerância 1e-10).

== Monte Carlo (10000 amostras, semente 3) ==
MQO: média 0,7211, dp 0,0707 (teórico 0,0703)
Extremos: média 0,7205, dp 0,1126 (teórico 0,1118)

== Interpretação ==
Um ano a mais de estudo está associado a US$ 0,72 a mais no salário-hora médio.
91% da variação do salário médio é explicada pela escolaridade.
Os dois estimadores são não viesados, mas o de MQO tem menor variância (Gauss-Markov).
```

## Relação com a aula

- Capítulo: [ECO-CH03 — Modelo de regressão de duas variáveis: o problema da estimação](../../../aulas/parte-1-equacao-unica/cap03-estimacao-mqo/README.md)
- Slides: [cap03_aula.pdf](../../../aulas/parte-1-equacao-unica/cap03-estimacao-mqo/slides/cap03_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 3.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
