# ECO-CH04 — Normalidade, máxima verossimilhança e distribuição amostral

**Problema econômico.** Para testar se o retorno da educação é, por exemplo, maior
que 0,60, precisamos conhecer a distribuição de $\hat\beta_2$. O que garante isso?

**Modelo.** MCRLN: $u_i\sim N(0,\sigma^2)$ independentes. Então
$\hat\beta_2\sim N(\beta_2,\sigma^2/\sum x_i^2)$ e $(n-2)\hat\sigma^2/\sigma^2\sim\chi^2_{n-2}$.
Por MV, $\tilde\beta=\hat\beta_{MQO}$ e $\tilde\sigma^2=\sum\hat u_i^2/n$ (Gujarati,
Seções 4.1 a 4.4 e Apêndice 4A).

**Hipóteses.** As do MCRL mais a normalidade dos erros.

**Dados.** Tabela 3.2 do livro (`dados/livro/tabela_3_2_salario_educacao.csv`) e
simulações com semente 4: teorema central do limite (soma de 12 uniformes) e
distribuição de $\hat\beta_2$ com erros normais e assimétricos.

**Limitações.** A normalidade é necessária para a inferência exata em amostras
pequenas, não para estimar; com erros assimétricos e $n=13$ a aproximação ainda é
razoável, mas não exata.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap04/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== sigma²: MQO × MV (n = 13) ==
MQO, SQR/(n-2): 0,8812
MV, SQR/n: 0,7456
razão (n-2)/n: 0,846
ln L máximo (statsmodels): -16,54
ln L pela fórmula: -16,54

== Probabilidade com sigma conhecido (beta2 = 0,60, sigma = 1) ==
ep de beta2: 0,0741
Z: 1,67
P(Z >= z): 0,047

== Qui-quadrado com 11 gl ==
quantis 2,5% e 97,5%: 3,816 e 21,92

== Simulações (semente 4) ==
TCL: soma de 12 uniformes tem variância 1,003 e curtose 2,910; 95,0% em |u| < 1,96
erros normais: dp(b2) = 0,0745, rejeição a 5% = 0,0510
erros assimétricos: dp(b2) = 0,0743, assimetria = 0,034, rejeição = 0,0559

== Interpretação ==
Se beta2 fosse 0,60, uma estimativa >= 0,7241 ocorreria em 4,7% das amostras.
O MV subestima sigma² em amostras pequenas; o viés some quando n cresce.
```

## Relação com a aula

- Capítulo: [ECO-CH04 — Modelo clássico de regressão linear normal (MCRLN)](../../../aulas/parte-1-equacao-unica/cap04-mcrln/README.md)
- Slides: [cap04_aula.pdf](../../../aulas/parte-1-equacao-unica/cap04-mcrln/slides/cap04_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 4.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
