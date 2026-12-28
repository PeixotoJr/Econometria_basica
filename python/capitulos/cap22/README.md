# ECO-CH22 — Previsão: Box-Jenkins, VAR e ARCH

**Problema econômico.** Como prever uma série usando apenas o seu passado (e o de
séries relacionadas)? E como modelar períodos de volatilidade alta?

**Modelo.** Identificação de AR/MA pela FAC e FACP; estimação de ARIMA por máxima
verossimilhança; diagnóstico de Ljung-Box; previsões com intervalos; VAR com escolha
de defasagens pelo CIA, causalidade de Granger e resposta a impulso; teste ARCH-LM
(Gujarati, Seções 22.1 a 22.11).

**Hipóteses.** Séries estacionárias (ou diferenciadas); resíduos ruído branco.

**Dados.** `dados/didaticos/serie_ar2.csv` (semente 13), `var_bivariado.csv`
(semente 22) e `retornos_arch.csv` (semente 23). A série MA(1) da identificação é
simulada com a semente 13, continuando a sequência da AR(2).

**Limitações.** Previsões de modelos estacionários convergem para a média; os
intervalos crescem com o horizonte. O VAR tem muitos parâmetros e pouca teoria.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap22/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Identificação (AR(2) simulado) ==
FAC: 0,65; 0,60; 0,45   FACP: 0,66; 0,31; -0,03
CIA: AR(1) 433,3; AR(2) 421,3; ARMA(1,1) 423,5

== Estimação, diagnóstico e previsão ==
mu = 100,51; a1 = 0,457 (0,078); a2 = 0,298 (0,087); Q(10) = 4,27
h = 1: 101,14 [99,26; 103,01]
h = 2: 101,08 [99,02; 103,14]
h = 3: 100,96 [98,69; 103,23]

== VAR e ARCH ==
VAR(1): Granger y2 -> y1: F = 12,67
ARCH-LM = 84,89 (p = 0,0000)

== Interpretação ==
FAC decai e FACP corta após 2: AR(2), confirmado pelo CIA. As previsões voltam à
média e os intervalos alargam com o horizonte.
```

## Relação com a aula

- Capítulo: [ECO-CH22 — Econometria de séries temporais: previsão](../../../aulas/parte-4-simultaneas-series/cap22-series-temporais-previsao/README.md)
- Slides: [cap22_aula.pdf](../../../aulas/parte-4-simultaneas-series/cap22-series-temporais-previsao/slides/cap22_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 22.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
