# ECO-CH15 — Resposta qualitativa: MPL, logit, probit e Poisson

**Problema econômico.** Como a nota de um candidato afeta a probabilidade de
aprovação em um processo seletivo?

**Modelo.** MPL $P_i=\beta_1+\beta_2X_i$; logit $P_i=1/(1+e^{-Z_i})$; probit
$P_i=\Phi(Z_i)$, com $Z_i=\beta_1+\beta_2X_i$, estimados por máxima verossimilhança;
razão de chances $e^{\beta_2}$; efeitos marginais; logit agrupado por MQP; modelo de
Poisson para contagens (Gujarati, Seções 15.1 a 15.12).

**Hipóteses.** Observações independentes; forma funcional logística (ou normal) para
a probabilidade.

**Dados.** `dados/didaticos/aprovacao_selecao.csv` (simulada, semente 15, $n=300$).
A contagem para o Poisson é simulada a seguir na mesma sequência de sorteios.

**Limitações.** O MPL pode prever probabilidades fora de $[0,1]$; coeficientes de
logit e probit não são efeitos marginais; pseudo-$R^2$ não se compara ao $R^2$ do MQO.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap15/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Logit (n = 300) ==
L = -6,611 + 1,017 Nota; ep (0,816) (0,119); z = 8,56
pseudo-R² = 0,30; acertos = 78%
razão de chances = 2,77; efeito marginal na média = 0,225

== Probit e MPL ==
probit: b2 = 0,593; razão logit/probit = 1,71
MPL: P prevista entre 0,07 e 1,10

== Probabilidades previstas ==
nota 6: logit 0,376, probit 0,380, MPL 0,402
nota 7: logit 0,625, probit 0,613, MPL 0,577
nota 8: logit 0,822, probit 0,811, MPL 0,752
nota 9: logit 0,927, probit 0,930, MPL 0,926

== Poisson ==
b2 = 0,1408; razão de taxas = 1,151

== Interpretação ==
Um ponto a mais na nota multiplica as chances de aprovação por 2,77;
na nota média, eleva a probabilidade em cerca de 22,5 p.p.
```

## Relação com a aula

- Capítulo: [ECO-CH15 — Modelos de regressão de resposta qualitativa](../../../aulas/parte-3-topicos/cap15-resposta-qualitativa/README.md)
- Slides: [cap15_aula.pdf](../../../aulas/parte-3-topicos/cap15-resposta-qualitativa/slides/cap15_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 15.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
