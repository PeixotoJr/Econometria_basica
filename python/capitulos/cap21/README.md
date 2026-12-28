# ECO-CH21 — Raiz unitária, regressão espúria e cointegração

**Problema econômico.** Duas séries macroeconômicas que crescem no tempo parecem
fortemente relacionadas. A relação é real ou espúria?

**Modelo.** Passeio aleatório $Y_t=Y_{t-1}+u_t$; Dickey-Fuller aumentado
$\Delta Y_t=\beta_1+\delta Y_{t-1}+\sum\alpha_i\Delta Y_{t-i}+\varepsilon_t$; correlograma
e Ljung-Box; regressão espúria ($R^2>d$); cointegração de Engle-Granger; modelo de
correção de erro $\Delta Y_t=\alpha_0+\alpha_1\Delta X_t+\alpha_2\hat u_{t-1}+\varepsilon_t$
(Gujarati, Seções 21.1 a 21.11).

**Hipóteses.** Séries geradas por processos conhecidos (simulação).

**Dados.** `dados/didaticos/series_raiz_unitaria.csv` (semente 21, $T=150$); o
Monte Carlo de regressões espúrias usa a mesma semente, continuando a sequência.

**Limitações.** Os testes de raiz unitária têm baixo poder perto de $\rho=1$; o
resultado depende da inclusão de constante e tendência.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap21/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Dickey-Fuller aumentado (com constante) ==
passeio em nível: tau = -0,57, p = 0,88
primeira diferença: tau = -11,18

== Regressão espúria (pa2 sobre pa1, independentes) ==
b = 1,33; t = 8,08; R² = 0,31; d = 0,04

== Cointegração (Engle-Granger) ==
y e pa1: tau = -10,04; pa2 e pa1: tau = -1,87 (p = 0,60)
MCE: alfa2 = -0,805 (t = -9,96)

== Monte Carlo (1000 pares de passeios independentes, n = 100) ==
|t| > 1,98 em 77,8% das regressões

== Interpretação ==
O passeio é I(1); pa2 e pa1 não têm relação, mas o t é enorme: regressão espúria.
y e pa1 são cointegradas: a regressão em nível tem sentido, e o MCE corrige desvios.
```

## Relação com a aula

- Capítulo: [ECO-CH21 — Econometria de séries temporais: alguns conceitos básicos](../../../aulas/parte-4-simultaneas-series/cap21-series-temporais-conceitos/README.md)
- Slides: [cap21_aula.pdf](../../../aulas/parte-4-simultaneas-series/cap21-series-temporais-conceitos/slides/cap21_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 21.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
