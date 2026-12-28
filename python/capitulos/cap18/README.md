# ECO-CH18 — Viés de simultaneidade no modelo keynesiano

**Problema econômico.** Ao regredir o consumo na renda, o MQO estima bem a
propensão marginal a consumir se a renda depende do próprio consumo?

**Modelo.** $C_t=\beta_0+\beta_1Y_t+u_t$ e $Y_t=C_t+I_t$, com $I_t$ exógeno. Forma
reduzida $Y_t=\beta_0/(1-\beta_1)+I_t/(1-\beta_1)+u_t/(1-\beta_1)$, logo
$\operatorname{cov}(Y_t,u_t)\ne0$ e
$\operatorname{plim}\hat\beta_1=\beta_1+(1-\beta_1)\sigma_u^2/(\sigma_I^2+\sigma_u^2)$
(Gujarati, Seções 18.1 a 18.3).

**Hipóteses.** $\beta_0=10$, $\beta_1=0{,}75$, $\sigma_I^2=20$, $\sigma_u^2=5$ na simulação.

**Dados.** Simulação de Monte Carlo com semente 18 (não há base em `dados/`).

**Limitações.** O viés não desaparece com $n$ grande: o MQO é inconsistente. As
soluções (MQI, MQ2E) estão nos Caps. 19 e 20.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap18/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== MQO da PMgC (verdadeira 0.75; plim 0,80) ==
n =   20: média 0,7992, dp 0,0239
n =  200: média 0,8000, dp 0,0071
n = 5000: média 0,8000, dp 0,0015

== Uma amostra (n = 40) ==
MQO: 0,7840; MQI: 0,7644; corr(Y, u) = 0,46

== Interpretação ==
O MQO converge para 0,80, não para 0,75: aumentar a amostra só reduz a dispersão
em torno do valor errado. O MQI, pela forma reduzida, recupera a PMgC.
```

## Relação com a aula

- Capítulo: [ECO-CH18 — Modelos de equações simultâneas](../../../aulas/parte-4-simultaneas-series/cap18-equacoes-simultaneas/README.md)
- Slides: [cap18_aula.pdf](../../../aulas/parte-4-simultaneas-series/cap18-equacoes-simultaneas/slides/cap18_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 18.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
