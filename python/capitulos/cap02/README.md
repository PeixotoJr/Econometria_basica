# ECO-CH02 — Função de regressão populacional e amostral

**Problema econômico.** Como o consumo semanal médio das famílias varia com a renda?

**Modelo.** Na população hipotética da Tabela 2.1, a FRP é
$E(Y\mid X_i)=\beta_1+\beta_2X_i$. Com uma amostra (Tabela 2.4), estima-se a FRA
$\hat Y_i=\hat\beta_1+\hat\beta_2X_i$ (Gujarati, Seções 2.1 a 2.6).

**Hipóteses.** A FRP é linear nos parâmetros; o erro $u_i=Y_i-E(Y\mid X_i)$ tem
média condicional zero.

**Dados.** `dados/livro/tabela_2_1_renda_consumo.csv` (60 famílias) e
`dados/livro/tabela_2_4_amostra.csv` (uma família por nível de renda), do livro.

**Limitações.** Cada amostra gera uma FRA diferente; a simulação mostra quanto a
inclinação estimada varia de amostra para amostra.

## Como executar

A partir da raiz do repositório, com o ambiente instalado (`pip install -r requirements.txt` e `pip install -e .`):

```bash
python python/capitulos/cap02/exemplo.py
```

O notebook [`exemplo.ipynb`](exemplo.ipynb) tem as mesmas células. A função `resultados()` devolve os números usados nos slides; eles são conferidos por `tests/reprodutibilidade/`.

## Saída esperada

Obtida executando o script com as versões de `requirements.txt`:

```text
== População (Tabela 2.1) ==
famílias: 60
consumo médio geral: 121,20
E(Y | X=140): 101
E(Y | X=260): 173
FRP: E(Y|X) = 17 + 0,6 X

== Amostra (Tabela 2.4) ==
FRA: Ŷ = 24,4545 + 0,5091 X; r² = 0,9621

== Distribuição amostral de b2 (5000 amostras, semente 2) ==
média: 0,6001
desvio padrão: 0,0659
95% central: [0,468; 0,722]

== Interpretação ==
Na população, R$ 1 a mais de renda eleva o consumo médio em 0,6.
A amostra estima 0,5091; outras amostras dariam outros valores,
centrados em 0,60 (o estimador é não viesado).
```

## Relação com a aula

- Capítulo: [ECO-CH02 — Análise de regressão com duas variáveis: algumas ideias básicas](../../../aulas/parte-1-equacao-unica/cap02-duas-variaveis-ideias/README.md)
- Slides: [cap02_aula.pdf](../../../aulas/parte-1-equacao-unica/cap02-duas-variaveis-ideias/slides/cap02_aula.pdf)
- Livro: GUJARATI e PORTER (2011), Capítulo 2.

---

*Gerado por `scripts/gerar_exemplos.py` a partir de `exemplo.py`. Não edite à mão.*
