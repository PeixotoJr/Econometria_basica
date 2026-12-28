# ECO-CH12 — Autocorrelação: erros AR(1)

**Problema econômico.** Em séries temporais, choques persistem: um erro positivo
hoje tende a ser seguido por outro amanhã. O que isso faz com MQO e como corrigir?

**Modelo.** $Y_t=\beta_1+\beta_2X_t+u_t$ com $u_t=\rho u_{t-1}+\varepsilon_t$.
Diagnóstico: estatística $d$ de Durbin-Watson, teste de Breusch-Godfrey e teste das
carreiras (*runs*). Correção: ep de Newey-West, MQGF (Cochrane-Orcutt iterativo,
`GLSAR`), primeiras diferenças e diferença generalizada (Gujarati, Seções 12.1 a 12.11).

**Hipóteses.** MCRL exceto ausência de autocorrelação; na simulação, $\rho=0{,}7$.

**Dados.** `dados/didaticos/serie_ar1.csv` (simulada, semente 12, $T=50$);
especificação errada com semente 5 e Monte Carlo com semente 3.

**Limitações.** "Autocorrelação" nos resíduos pode ser sintoma de variável omitida
ou forma funcional errada (12.8): teste a especificação antes de corrigir.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap12/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== MQO e diagnóstico (T = 50) ==
y = 11,575 + 1,448 x (ep 0,030)
d = 0,665; rho ≈ 1 - d/2 = 0,67; BG(1) LM = 22,1
carreiras: 12 (esperado 26,0), z = -4,00

== Correções de beta2 (verdadeiro 1,5) ==
Newey-West: ep 0,043
MQGF (GLSAR): 1,479 (ep 0,050), rho = 0,69
primeiras diferenças: 1,510; diferença generalizada: 1,475

== Especificação errada ==
tendência linear em série quadrática: d = 0,126; modelo correto: d = 1,949

== Monte Carlo (3000 amostras) ==
dp verdadeiro de b2 = 0,242; ep usual médio = 0,145

== Interpretação ==
Com rho > 0, o ep usual é otimista: os testes t ficam inflados.
```

## Relação com a aula

- Capítulo: [ECO-CH12 — Autocorrelação: o que acontece se os termos de erro são correlacionados?](../../../aulas/parte-2-relaxamento-hipoteses/cap12-autocorrelacao/README.md)
- Slides: [cap12_aula.pdf](../../../aulas/parte-2-relaxamento-hipoteses/cap12-autocorrelacao/slides/cap12_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 12.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
