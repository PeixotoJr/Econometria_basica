# ECO-CH14 — Mínimos quadrados não lineares: crescimento exponencial

**Problema econômico.** O número de usuários de um aplicativo cresce a que taxa
mensal? Quantos usuários haverá no mês 8?

**Modelo.** $Y_i=\beta_1e^{\beta_2X_i}+u_i$, com erro **aditivo**: intrinsecamente
não linear. Estimação por MQNL com o algoritmo de Gauss-Newton (linearização
iterativa), conferida com `scipy.optimize.curve_fit`; busca em grade; comparação com
o log-lin, que supõe erro multiplicativo (Gujarati, Seções 14.1 a 14.4).

**Hipóteses.** Erros independentes com variância constante; inferência válida em
grandes amostras (ep assintóticos).

**Dados.** `dados/didaticos/crescimento_app.csv` (didática, 7 meses).

**Limitações.** Com $n=7$ os ep assintóticos são apenas indicativos; valores iniciais
ruins podem levar a mínimos locais.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap14/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Gauss-Newton ==
iteração 0: b1 = 2,0000, b2 = 0,3500, SQR = 37,4407
iteração 1: b1 = 2,2109, b2 = 0,3032, SQR = 0,2735
iteração 2: b1 = 2,2710, b2 = 0,2962, SQR = 0,0602
iteração 3: b1 = 2,2720, b2 = 0,2962, SQR = 0,0602

== Resultado (curve_fit) ==
Ŷ = 2,272 exp(0,2962 X); ep 0,040 e 0,0029
previsão para o mês 8: 24,3 mil
log-lin: b2 = 0,2962, b1 = 2,271

== Interpretação ==
Crescimento instantâneo de 29,6% ao mês; composto de 34,5%.
O algoritmo converge em 3 iterações a partir de valores iniciais razoáveis.
```

## Relação com a aula

- Capítulo: [ECO-CH14 — Modelos de regressão não linear](../../../aulas/parte-3-topicos/cap14-regressao-nao-linear/README.md)
- Slides: [cap14_aula.pdf](../../../aulas/parte-3-topicos/cap14-regressao-nao-linear/slides/cap14_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 14.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
