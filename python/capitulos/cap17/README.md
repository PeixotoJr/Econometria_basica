# ECO-CH17 — Modelos dinâmicos: Koyck, variáveis instrumentais e Granger

**Problema econômico.** O efeito da propaganda sobre as vendas se distribui no
tempo. Qual o efeito de longo prazo e quanto tempo leva para metade dele ocorrer?

**Modelo.** Koyck: $V_t=\alpha(1-\lambda)+\beta_0A_t+\lambda V_{t-1}+v_t$, com
$v_t=u_t-\lambda u_{t-1}$. Longo prazo $\beta_0/(1-\lambda)$; defasagem média
$\lambda/(1-\lambda)$; mediana $-\ln2/\ln\lambda$. Como $V_{t-1}$ se correlaciona com
$v_t$, usa-se $A_{t-1}$ como instrumento; $h$ de Durbin; causalidade de Granger
(Gujarati, Seções 17.1 a 17.14).

**Hipóteses.** Pesos geometricamente decrescentes; instrumento correlacionado com
$V_{t-1}$ e não com $v_t$.

**Dados.** `dados/didaticos/vendas_propaganda.csv` (semente 17, verdadeiros
$\beta_0=0{,}4$ e $\lambda=0{,}6$) e `granger_xy.csv` (semente 171).

**Limitações.** Causalidade de Granger indica precedência temporal, não causalidade
no sentido econômico.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap17/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Koyck por MQO (inconsistente) ==
b0 = 0,5116; lambda = 0,4764; longo prazo 0,977; defasagem média 0,91
d = 2,757; h de Durbin = -6,21

== Koyck por variáveis instrumentais (A_(t-1) como instrumento) ==
b0 = 0,4530; lambda = 0,5686; longo prazo 1,050

== Granger (2 defasagens) ==
x -> y: F = 6,25 (p = 0,0027)
y -> x: F = 0,27 (p = 0,7659)

== Interpretação ==
O MQO estima lambda = 0,48, longe do verdadeiro 0,6, porque
V_(t-1) se correlaciona com o erro MA(1); a VI fica mais próxima de 0,4 e 0,6.
x precede y (Granger), mas y não precede x.
```

## Relação com a aula

- Capítulo: [ECO-CH17 — Modelos econométricos dinâmicos: modelos autorregressivos e com defasagens distribuídas](../../../aulas/parte-3-topicos/cap17-modelos-dinamicos/README.md)
- Slides: [cap17_aula.pdf](../../../aulas/parte-3-topicos/cap17-modelos-dinamicos/slides/cap17_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 17.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
