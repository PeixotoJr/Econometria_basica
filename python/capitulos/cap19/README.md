# ECO-CH19 — Identificação e teste de simultaneidade de Hausman

**Problema econômico.** Com dados de preço e quantidade de equilíbrio, é possível
estimar a curva de oferta? E como saber se o preço é de fato endógeno?

**Modelo.** Demanda $Q=\alpha_0+\alpha_1P+\alpha_2R+u_1$ e oferta
$Q=\beta_0+\beta_1P+\beta_2C+u_2$; cada equação exclui uma predeterminada
(identificação exata pela condição de ordem). Teste de Hausman: regredir $P$ em $R$ e
$C$, obter $\hat v$ e testar seu coeficiente na equação de oferta (Gujarati,
Seções 19.1 a 19.5).

**Hipóteses.** $R$ e $C$ exógenos; $\alpha_2\ne0$ e $\beta_2\ne0$ (condição de posto).

**Dados.** `dados/didaticos/oferta_demanda.csv` (semente 19, $n=100$; verdadeiros
$\alpha=(100,-2,1)$ e $\beta=(10,3,-4)$).

**Limitações.** O teste depende da validade dos instrumentos; com instrumentos
fracos, ele perde poder.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap19/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Passo 1: forma reduzida do preço ==
P = 17,59 + 0,2063 R + 0,8012 C

== Passo 2: teste de Hausman na oferta ==
coeficiente de v = -2,84; t = -10,3
MQO na oferta: beta1 = 2,23 (ep 0,17); com v (equivale a VI): 2,87

== Interpretação ==
O t de v rejeita a ausência de simultaneidade: o preço é endógeno e o MQO, viesado
(verdadeiro beta1 = 3).
```

## Relação com a aula

- Capítulo: [ECO-CH19 — O problema da identificação](../../../aulas/parte-4-simultaneas-series/cap19-identificacao/README.md)
- Slides: [cap19_aula.pdf](../../../aulas/parte-4-simultaneas-series/cap19-identificacao/slides/cap19_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 19.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
