# ECO-CH10 — Multicolinearidade: consumo, renda e riqueza

**Problema econômico.** O consumo depende da renda e da riqueza. Quando as duas
andam juntas, é possível separar seus efeitos?

**Modelo.** $Y_i=\beta_1+\beta_2X_{2i}+\beta_3X_{3i}+u_i$;
$\operatorname{var}(\hat\beta_2)=\sigma^2/[\sum x_{2i}^2(1-r_{23}^2)]$;
FIV $=1/(1-R_j^2)$; índice de condição; medidas corretivas (Gujarati, Seções 10.1
a 10.9; Exemplo 10.1).

**Hipóteses.** MCRL; colinearidade alta, mas não perfeita.

**Dados.** `dados/livro/tabela_10_5_consumo_renda_riqueza.csv` (Tabela 10.5 do livro).

**Limitações.** Multicolinearidade é um problema da amostra, não do estimador (MQO
continua MELNT); excluir uma variável relevante troca imprecisão por viés.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap10/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== Regressão (Exemplo 10.1) ==
Y = 24,77 + 0,9415 X2 -0,0424 X3
ep: (6,75) (0,823) (0,081); t: 1,14 e -0,53
R² = 0,964; F = 92,4

== Diagnóstico ==
r23 = 0,999; FIV = 482; índice de condição = 166,2
regressões simples: renda 0,509 (t = 14,2); riqueza 0,0498 (t = 13,3)

== Medidas corretivas ==
restrição beta3 = 0,1 beta2: coeficiente 0,2518
primeiras diferenças: renda 0,3441; riqueza 0,0095

== Interpretação ==
F altíssimo e nenhum t significativo: sintoma clássico de multicolinearidade.
A riqueza aparece com sinal negativo: os dados não separam os dois efeitos.
```

## Relação com a aula

- Capítulo: [ECO-CH10 — Multicolinearidade: o que acontece se os regressores estiverem correlacionados?](../../../aulas/parte-2-relaxamento-hipoteses/cap10-multicolinearidade/README.md)
- Slides: [cap10_aula.pdf](../../../aulas/parte-2-relaxamento-hipoteses/cap10-multicolinearidade/slides/cap10_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 10.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
