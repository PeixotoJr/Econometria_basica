# ECO-CH11 — Heterocedasticidade: P&D e vendas

**Problema econômico.** Empresas grandes variam mais seus gastos com P&D do que as
pequenas. Isso compromete a regressão? Como detectar e corrigir?

**Modelo.** $\text{PD}_i=\beta_1+\beta_2\text{Vendas}_i+u_i$ com
$\operatorname{var}(u_i)=\sigma_i^2$. Testes de Park, Glejser, Spearman,
Goldfeld-Quandt, Breusch-Pagan-Godfrey e White; correções: ep robustos de White,
MQP com $w_i=1/X_i^2$ e transformação $Y/X$ (Gujarati, Seções 11.1 a 11.8).

**Hipóteses.** MCRL exceto homocedasticidade; na simulação, $\sigma_i=0{,}012X_i$.

**Dados.** `dados/didaticos/pd_vendas.csv` (simulada, semente 2024, $n=50$); a
simulação de cobertura usa a semente 1.

**Limitações.** Os testes de Park e Glejser supõem uma forma para $\sigma_i$; o
ep de White vale em amostras grandes. Heterocedasticidade aparente pode ser erro de
especificação (forma funcional).

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap11/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== MQO (n = 50) ==
PD = 0,2438 + 0,0487 Vendas; ep (0,0714) (0,0025)

== Testes ==
Breusch-Pagan LM = 9,29 (p = 0,002); White LM = 9,55 (p = 0,008)
Park: b = 1,289 (t = 2,55); Goldfeld-Quandt lambda = 6,37 (crítico 2,22)

== Correções ==
ep robusto HC1 de beta2 = 0,0030 (usual 0,0025)
MQP: beta2 = 0,0483 (ep 0,0024)

== Cobertura dos IC de 95% (3000 amostras) ==
ep usual: 93,5%; ep robusto: 93,7%

== Interpretação ==
Os testes rejeitam a homocedasticidade; a estimativa pontual do MQO quase não muda,
mas o ep usual subestima a incerteza. O MQP, que usa a forma de sigma_i, é o mais
eficiente.
```

## Relação com a aula

- Capítulo: [ECO-CH11 — Heterocedasticidade: o que acontece se a variância do erro não é constante?](../../../aulas/parte-2-relaxamento-hipoteses/cap11-heterocedasticidade/README.md)
- Slides: [cap11_aula.pdf](../../../aulas/parte-2-relaxamento-hipoteses/cap11-heterocedasticidade/slides/cap11_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 11.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
