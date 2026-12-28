# ECO-CH20 — Métodos de equações simultâneas: MQI e MQ2E

**Problema econômico.** Como estimar a curva de oferta de um mercado quando preço e
quantidade são determinados juntos?

**Modelo.** Forma reduzida $P=\Pi_0+\Pi_1R+\Pi_2C$, $Q=\Pi_3+\Pi_4R+\Pi_5C$.
MQI (identificação exata): $\hat\beta_1=\hat\Pi_4/\hat\Pi_1$, etc. MQ2E: 1º estágio
$P$ em todas as predeterminadas, 2º estágio com $\hat P$; ep corretos pelo
`linearmodels`; teste de Sargan na equação superidentificada (Gujarati, Seções 20.1 a
20.6).

**Hipóteses.** Instrumentos exógenos e relevantes.

**Dados.** `dados/didaticos/oferta_demanda.csv` (semente 19) e
`oferta_demanda_riqueza.csv` (semente 20, demanda também depende da riqueza $W$).

**Limitações.** MQI e MQ2E são consistentes, mas viesados em amostras pequenas; o
ep do 2º estágio feito "à mão" está errado; instrumentos fracos geram estimativas
pouco confiáveis.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap20/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Forma reduzida ==
P = 17,59 + 0,2063 R + 0,8012 C
Q = 65,22 + 0,5919 R -1,6397 C

== Oferta (verdadeiro: 10 + 3P - 4C) ==
MQI: 14,76 + 2,87 P -3,94 C
MQO: beta1 = 2,230 (ep 0,166)
2º estágio à mão: 2,869 (ep 0,130); MQ2E: 2,869 (ep 0,200)

== Demanda (verdadeiro: 100 - 2P + R) ==
MQI: 101,2 -2,05 P + 1,01 R

== Oferta superidentificada ==
MQI via R: 2,749; via W: 3,396
MQ2E: Q = 15,92 + 2,793 P -3,792 C; Sargan = 1,545 (p = 0,21)

== Interpretação ==
O MQO subestima a inclinação da oferta; MQI e MQ2E coincidem na identificação exata.
O ep do 2º estágio feito à mão subestima a incerteza em 35%.
```

## Relação com a aula

- Capítulo: [ECO-CH20 — Métodos de equações simultâneas](../../../aulas/parte-4-simultaneas-series/cap20-metodos-eq-simultaneas/README.md)
- Slides: [cap20_aula.pdf](../../../aulas/parte-4-simultaneas-series/cap20-metodos-eq-simultaneas/slides/cap20_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 20.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
