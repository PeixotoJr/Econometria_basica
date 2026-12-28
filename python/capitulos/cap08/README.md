# ECO-CH08 — Inferência na regressão múltipla

**Problema econômico.** Escolaridade e experiência explicam o salário em conjunto?
Um ano de estudo vale mais que um de experiência? A produção tem retornos constantes
de escala? A relação mudou entre dois períodos?

**Modelo.** Testes $t$ individuais; $F$ global; $t$ para $\beta_2=\beta_3$; $F$
incremental; mínimos quadrados restritos ($\beta_2+\beta_3=1$), razão de
verossimilhança e Wald; teste de Chow; teste MWD (linear × log-linear)
(Gujarati, Seções 8.3 a 8.10).

**Hipóteses.** MCRLN com $k$ regressores.

**Dados.** Didáticos: `salario_educ_exper`, `cobb_douglas` (semente 7) e
`poupanca_renda` (teste de Chow).

**Limitações.** O teste de Chow indica se houve mudança, não qual coeficiente
mudou; com $n$ pequeno, o poder dos testes é baixo.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap08/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Modelo salarial (gl = 9) ==
t(educ) = 34,9; t(exper) = 14,3; F = 611,2 (crítico 4,26)
H0: beta_educ = beta_exper -> ep = 0,0629, t = 19,3
F incremental da experiência = 203,2 = t² (203,2)

== Cobb-Douglas: retornos constantes ==
SQR NR = 0,0003851; SQR R = 0,0003873; F = 0,04, p = 0,85

== Teste de Chow ==
SQR R = 5,725; SQR1 = 0,701; SQR2 = 0,969
F = 19,42 (crítico 3,63); PMgS 0,070 e 0,215

== Teste MWD ==
Z1: t = -0,59; Z2: t = 0,27

== Interpretação ==
Os dois regressores são significantes, individual e conjuntamente.
Um ano de estudo vale significativamente mais que um ano de experiência.
Não se rejeitam retornos constantes de escala (p = 0,85).
O teste de Chow rejeita a estabilidade: a propensão a poupar mudou entre os períodos.
```

## Relação com a aula

- Capítulo: [ECO-CH08 — Análise de regressão múltipla: o problema da inferência](../../../aulas/parte-1-equacao-unica/cap08-multipla-inferencia/README.md)
- Slides: [cap08_aula.pdf](../../../aulas/parte-1-equacao-unica/cap08-multipla-inferencia/slides/cap08_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 8.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
