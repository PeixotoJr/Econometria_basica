# ECO-CH16 — Dados em painel: empilhado, efeitos fixos e efeitos aleatórios

**Problema econômico.** Firmas que investem mais lucram mais? Comparar firmas
diferentes mistura o efeito do investimento com características não observadas.

**Modelo.** MQO empilhado $Y_{it}=\beta_1+\beta_2X_{it}+u_{it}$; efeitos fixos por
MQVD ($N-1$ dummies) ou estimador dentro do grupo; efeitos aleatórios por MQG;
teste de Hausman e alternativa de Mundlak (Gujarati, Seções 16.1 a 16.9).

**Hipóteses.** EF: $\alpha_i$ pode correlacionar-se com $X_{it}$. EA: exige
$\operatorname{cov}(\varepsilon_i,X_{it})=0$.

**Dados.** `dados/didaticos/painel_firmas.csv` (3 firmas × 4 anos) e
`dados/didaticos/painel_simulado.csv` (50 × 8, semente 16, com $\alpha_i$
correlacionado com $X$). O teste de Hausman usa a mesma estimativa de $\sigma_u^2$
(a do EF) nas duas variâncias, o que garante $H\ge0$.

**Limitações.** EF não estima efeitos de variáveis fixas no tempo; o Hausman supõe
que EA é eficiente sob $H_0$.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap16/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Painel didático (3 firmas × 4 anos) ==
empilhado: b2 = -1,316 (ep 0,475); R² = 0,43
MQVD: b2 = 1,967 (ep 0,078); interceptos 16,37, 4,47, -7,43
dentro do grupo: 1,967; F interceptos iguais = 1065

== Painel simulado (50 × 8; beta2 verdadeiro = 0,5) ==
empilhado 0,717 (0,050); EF 0,527 (0,036); EA 0,552 (0,036)
sigma²_e = 0,970; sigma²_u = 0,961; rho = 0,50; theta = 0,67
Hausman H = 20,8 (p = 0,0000); Mundlak t = 4,56

== Interpretação ==
A heterogeneidade das firmas, correlacionada com o investimento, inverte o sinal do
MQO empilhado. O Hausman rejeita H0: usar efeitos fixos.
```

## Relação com a aula

- Capítulo: [ECO-CH16 — Modelos de regressão com dados em painel](../../../aulas/parte-3-topicos/cap16-dados-painel/README.md)
- Slides: [cap16_aula.pdf](../../../aulas/parte-3-topicos/cap16-dados-painel/slides/cap16_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 16.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
