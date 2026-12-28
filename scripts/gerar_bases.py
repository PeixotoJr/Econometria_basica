"""Gera as bases de dados do curso em ``dados/`` e o dicionário em ``dados/README.md``.

- Bases **didáticas** criadas para as aulas: valores fixos digitados nos slides.
- Bases **simuladas**: geradas aqui com ``np.random.default_rng(semente)``, na
  mesma ordem de sorteios usada para calcular os números dos slides.
- Tabelas do **livro** (Gujarati e Porter, 2011), incluídas com citação por
  decisão do professor responsável (ver ``dados/livro/README.md``).

Uso:
    python scripts/gerar_bases.py           # grava/atualiza os CSV e o dicionário
    python scripts/gerar_bases.py --check   # falha se algum arquivo divergir
"""

from __future__ import annotations

import argparse
import io
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
DADOS = RAIZ / "dados"
INI, FIM = "<!-- BASES:INICIO -->", "<!-- BASES:FIM -->"
LIVRO = "GUJARATI, D. N.; PORTER, D. C. *Econometria básica*. 5. ed. Porto Alegre: AMGH, 2011"


@dataclass
class Base:
    """Uma base de dados com seu dicionário."""

    nome: str
    colecao: str  # didaticos | livro
    descricao: str
    origem: str
    capitulos: list[int]
    variaveis: dict[str, tuple[str, str]]  # nome -> (descrição, unidade)
    df: pd.DataFrame = field(repr=False, default=None)


BASES: list[Base] = []


def nova(nome, colecao, descricao, origem, capitulos, variaveis, df):
    """Registra uma base, conferindo que as colunas batem com o dicionário."""
    assert list(df.columns) == list(variaveis), (nome, list(df.columns))
    BASES.append(Base(nome, colecao, descricao, origem, capitulos, variaveis, df))


# --------------------------------------------------------------------------- livro
POP_2_1 = {
    80: [55, 60, 65, 70, 75],
    100: [65, 70, 74, 80, 85, 88],
    120: [79, 84, 90, 94, 98],
    140: [80, 93, 95, 103, 108, 113, 115],
    160: [102, 107, 110, 116, 118, 125],
    180: [110, 115, 120, 130, 135, 140],
    200: [120, 136, 140, 144, 145],
    220: [135, 137, 140, 152, 157, 160, 162],
    240: [137, 145, 155, 165, 175, 189],
    260: [150, 152, 175, 178, 180, 185, 191],
}
nova(
    "tabela_2_1_renda_consumo",
    "livro",
    "População hipotética de 60 famílias: renda e consumo semanais.",
    f"{LIVRO}. Tabela 2.1.",
    [2],
    {"renda": ("Renda familiar semanal X", "US$"), "consumo": ("Consumo semanal Y", "US$")},
    pd.DataFrame([(x, y) for x, ys in POP_2_1.items() for y in ys], columns=["renda", "consumo"]),
)
nova(
    "tabela_2_4_amostra",
    "livro",
    "Amostra aleatória (uma família por nível de renda) da população da Tabela 2.1.",
    f"{LIVRO}. Tabela 2.4.",
    [2],
    {"renda": ("Renda familiar semanal X", "US$"), "consumo": ("Consumo semanal Y", "US$")},
    pd.DataFrame(
        {"renda": range(80, 261, 20), "consumo": [70, 65, 90, 95, 110, 115, 120, 140, 155, 150]}
    ),
)
SAL_3_2 = [
    4.4567,
    5.77,
    5.9787,
    7.3317,
    7.3182,
    6.5844,
    7.8182,
    7.8351,
    11.0223,
    10.6738,
    10.8361,
    13.615,
    13.531,
]
nova(
    "tabela_3_2_salario_educacao",
    "livro",
    "Salário-hora médio por anos de escolaridade.",
    f"{LIVRO}. Tabela 3.2.",
    [3, 4, 5, 6, 13],
    {"educ": ("Anos de escolaridade", "anos"), "salario": ("Salário-hora médio", "US$/hora")},
    pd.DataFrame({"educ": range(6, 19), "salario": SAL_3_2}),
)
nova(
    "tabela_10_5_consumo_renda_riqueza",
    "livro",
    "Dados hipotéticos de consumo, renda e riqueza (multicolinearidade).",
    f"{LIVRO}. Tabela 10.5.",
    [10],
    {
        "consumo": ("Gasto de consumo Y", "US$"),
        "renda": ("Renda X2", "US$"),
        "riqueza": ("Riqueza X3", "US$"),
    },
    pd.DataFrame(
        {
            "consumo": [70, 65, 90, 95, 110, 115, 120, 140, 155, 150],
            "renda": range(80, 261, 20),
            "riqueza": [810, 1009, 1273, 1425, 1633, 1876, 2052, 2201, 2435, 2686],
        }
    ),
)

# ------------------------------------------------------------- didáticas (fixas)
nova(
    "horas_nota",
    "didaticos",
    "Horas de estudo semanais e nota em uma prova.",
    "Criada para a aula (valores fixos).",
    [1],
    {"horas": ("Horas de estudo por semana", "horas"), "nota": ("Nota na prova", "pontos (0-10)")},
    pd.DataFrame({"horas": [2, 4, 6, 8, 10], "nota": [4, 5, 7, 8, 9]}),
)
nova(
    "capm_retornos",
    "didaticos",
    "Retornos excedentes de um ativo e do mercado.",
    "Criada para a aula (valores fixos).",
    [6],
    {
        "r_mercado": ("Retorno excedente do mercado", "%"),
        "r_ativo": ("Retorno excedente do ativo", "%"),
    },
    pd.DataFrame(
        {
            "r_mercado": [2.0, -1.5, 3.2, 0.8, -2.4, 4.1, 1.5, -0.7, 2.8, -3.0],
            "r_ativo": [2.9, -1.6, 4.3, 1.2, -3.1, 5.4, 1.7, -0.6, 3.9, -3.9],
        }
    ),
)
nova(
    "demanda_preco",
    "didaticos",
    "Preço e quantidade demandada.",
    "Criada para a aula (valores fixos).",
    [6],
    {"preco": ("Preço", "R$"), "quantidade": ("Quantidade demandada", "unidades")},
    pd.DataFrame({"preco": [1, 2, 3, 4, 5, 6], "quantidade": [120, 75, 58, 46, 39, 34]}),
)
nova(
    "receita_empresa",
    "didaticos",
    "Receita de uma empresa em 8 períodos.",
    "Criada para a aula (valores fixos).",
    [6],
    {"t": ("Período", "—"), "receita": ("Receita", "R$ mil")},
    pd.DataFrame({"t": range(1, 9), "receita": [200, 212, 223, 238, 251, 265, 282, 297]}),
)
nova(
    "engel_alimentacao",
    "didaticos",
    "Gasto total e gasto com alimentação (curva de Engel).",
    "Criada para a aula (valores fixos).",
    [6],
    {
        "gasto_total": ("Gasto total da família", "R$ mil"),
        "alimentacao": ("Gasto com alimentação", "R$ mil"),
    },
    pd.DataFrame(
        {
            "gasto_total": [1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15],
            "alimentacao": [0.55, 0.68, 0.84, 0.95, 1.05, 1.10, 1.22, 1.31, 1.37, 1.47],
        }
    ),
)
nova(
    "phillips",
    "didaticos",
    "Desemprego e inflação salarial (curva de Phillips).",
    "Criada para a aula (valores fixos).",
    [6],
    {"desemprego": ("Taxa de desemprego", "%"), "infl_salarial": ("Inflação salarial", "%")},
    pd.DataFrame(
        {
            "desemprego": [3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0],
            "infl_salarial": [7.6, 6.1, 5.3, 4.4, 4.0, 3.2, 2.6, 2.3, 2.0, 1.8],
        }
    ),
)
nova(
    "salario_educ_exper",
    "didaticos",
    "Salário, escolaridade e experiência de 12 trabalhadores.",
    "Criada para a aula (valores fixos).",
    [7, 8, 10, 13],
    {
        "salario": ("Salário-hora", "R$/hora"),
        "educ": ("Escolaridade", "anos"),
        "exper": ("Experiência", "anos"),
    },
    pd.DataFrame(
        {
            "salario": [12.6, 16.5, 16.7, 21.8, 20.5, 24.6, 23.9, 28.0, 22.7, 30.2, 26.5, 33.0],
            "educ": [8, 9, 11, 11, 12, 13, 14, 15, 16, 16, 17, 18],
            "exper": [10, 14, 8, 15, 10, 14, 9, 13, 4, 12, 6, 11],
        }
    ),
)
nova(
    "poupanca_renda",
    "didaticos",
    "Poupança e renda em dois períodos (teste de Chow).",
    "Criada para a aula (valores fixos, simulados com quebra na propensão a poupar).",
    [8],
    {
        "poupanca": ("Poupança", "R$ bi"),
        "renda": ("Renda", "R$ bi"),
        "periodo2": ("1 se segundo período", "0/1"),
    },
    pd.DataFrame(
        {
            "poupanca": [
                1.89,
                2.34,
                1.67,
                2.7,
                2.43,
                2.4,
                2.56,
                2.65,
                3.02,
                3.45,
                2.65,
                3.06,
                2.88,
                3.31,
                4.49,
                4.74,
                5.45,
                5.6,
                5.44,
                6.42,
            ],
            "renda": list(range(10, 29, 2)) + list(range(20, 39, 2)),
            "periodo2": [0] * 10 + [1] * 10,
        }
    ),
)
nova(
    "salario_regiao",
    "didaticos",
    "Salário médio em 12 estabelecimentos de três regiões.",
    "Criada para a aula (valores fixos).",
    [9],
    {"salario": ("Salário médio", "R$ mil"), "regiao": ("Região (NE, SE, S)", "categoria")},
    pd.DataFrame(
        {
            "salario": [3.1, 3.4, 2.9, 3.6, 4.2, 4.6, 4.0, 4.4, 3.8, 3.5, 3.9, 3.6],
            "regiao": ["NE"] * 4 + ["SE"] * 4 + ["S"] * 4,
        }
    ),
)
nova(
    "vendas_trimestrais",
    "didaticos",
    "Vendas trimestrais de uma loja em 4 anos.",
    "Criada para a aula (valores fixos).",
    [9],
    {
        "vendas": ("Vendas", "R$ mil"),
        "t": ("Tendência (trimestre)", "—"),
        "trim": ("Trimestre do ano (1 a 4)", "categoria"),
    },
    pd.DataFrame(
        {
            "vendas": [52, 58, 61, 75, 56, 63, 65, 80, 60, 66, 70, 84, 63, 70, 74, 89],
            "t": range(1, 17),
            "trim": [1, 2, 3, 4] * 4,
        }
    ),
)
nova(
    "custo_producao",
    "didaticos",
    "Custo total e quantidade produzida (função de custo).",
    "Simulada para a aula: custo cúbico com ruído, semente 7 (após a base cobb_douglas).",
    [7, 13],
    {"quantidade": ("Quantidade produzida", "unidades"), "custo": ("Custo total", "R$ mil")},
    pd.DataFrame(
        {
            "quantidade": range(1, 11),
            "custo": [246.0, 277.0, 293.1, 298.0, 305.4, 314.7, 323.8, 355.3, 399.2, 474.1],
        }
    ),
)
nova(
    "painel_firmas",
    "didaticos",
    "Painel de 3 firmas em 4 anos: investimento e lucro.",
    "Criada para a aula (valores fixos).",
    [16],
    {
        "firma": ("Firma", "categoria"),
        "ano": ("Ano", "1 a 4"),
        "invest": ("Investimento", "R$ mi"),
        "lucro": ("Lucro", "R$ mi"),
    },
    pd.DataFrame(
        {
            "firma": ["A"] * 4 + ["B"] * 4 + ["C"] * 4,
            "ano": [1, 2, 3, 4] * 3,
            "invest": [2, 3, 4, 5, 5, 6, 7, 8, 8, 9, 10, 11],
            "lucro": [20.5, 22, 24.5, 26, 14, 16.5, 18, 20.5, 8.5, 10, 12.5, 14],
        }
    ),
)
nova(
    "crescimento_app",
    "didaticos",
    "Usuários de um aplicativo nos 7 primeiros meses.",
    "Criada para a aula (valores fixos).",
    [14],
    {"mes": ("Mês", "1 a 7"), "usuarios": ("Usuários", "mil")},
    pd.DataFrame({"mes": range(1, 8), "usuarios": [3.1, 4.0, 5.6, 7.4, 9.9, 13.6, 18.0]}),
)


# ------------------------------------------------------------ didáticas (simuladas)
def _simuladas() -> None:
    # Caps. 7-8: Cobb-Douglas (semente 7; a mesma sequência gera custo_producao).
    rng = np.random.default_rng(7)
    L = np.array([10, 12, 15, 18, 20, 25, 30, 35, 40, 50])
    K = np.array([20, 22, 30, 28, 40, 45, 50, 65, 70, 90])
    Y = np.round(np.exp(1.5) * L**0.55 * K**0.45 * np.exp(rng.normal(0, 0.01, 10)), 2)
    q = np.arange(1, 11.0)
    custo = np.round(193 + 63.5 * q - 12.9 * q**2 + 0.94 * q**3 + rng.normal(0, 3, 10), 1)
    fixo = next(b for b in BASES if b.nome == "custo_producao").df["custo"].to_numpy()
    assert np.allclose(custo, fixo), "custo_producao diverge da simulação"
    nova(
        "cobb_douglas",
        "didaticos",
        "Produção, trabalho e capital de 10 firmas.",
        "Simulada: Y = e^1,5 L^0,55 K^0,45 e^u, u ~ N(0; 0,01²), semente 7.",
        [7, 8],
        {"L": ("Trabalho", "mil horas"), "K": ("Capital", "R$ mi"), "Y": ("Produção", "mil un.")},
        pd.DataFrame({"L": L, "K": K, "Y": Y}),
    )

    # Cap. 9: salário por gênero e remuneração segmentada (mesma sequência, semente 9).
    rng = np.random.default_rng(9)
    educ = np.array([8, 10, 11, 12, 12, 14, 15, 16] * 2, dtype=float)
    fem = np.array([0] * 8 + [1] * 8)
    lnw = np.round(1.0 + 0.09 * educ - 0.20 * fem + 0.01 * fem * educ + rng.normal(0, 0.04, 16), 3)
    nova(
        "salario_genero",
        "didaticos",
        "Log do salário, escolaridade e sexo de 16 trabalhadores.",
        "Simulada: ln w = 1 + 0,09 educ - 0,20 fem + 0,01 fem·educ + e, e ~ N(0; 0,04²); "
        "semente 9.",
        [9],
        {
            "lnw": ("Log do salário-hora", "ln(R$/hora)"),
            "educ": ("Escolaridade", "anos"),
            "fem": ("1 se mulher", "0/1"),
        },
        pd.DataFrame({"lnw": lnw, "educ": educ, "fem": fem}),
    )
    X = np.array([2, 4, 6, 8, 10, 12, 14, 16, 18, 20.0])
    Yc = np.round(1 + 0.5 * X + 0.6 * np.maximum(X - 10, 0) + rng.normal(0, 0.3, 10), 2)
    nova(
        "comissao_vendas",
        "didaticos",
        "Comissão e vendas de 10 vendedores (regressão segmentada).",
        "Simulada: Y = 1 + 0,5X + 0,6(X-10)·D, D=1 se X>10; erro N(0; 0,3²); semente 9 "
        "(após salario_genero).",
        [9],
        {"comissao": ("Comissão", "R$ mil"), "vendas": ("Vendas", "R$ mil")},
        pd.DataFrame({"comissao": Yc, "vendas": X}),
    )

    # Cap. 11: P&D e vendas, heterocedástico.
    rng = np.random.default_rng(2024)
    vendas = np.round(rng.uniform(5, 50, 50), 1)
    pdg = 0.2 + 0.05 * vendas + rng.normal(0, 0.012 * vendas)
    nova(
        "pd_vendas",
        "didaticos",
        "Gastos com P&D e vendas de 50 empresas (heterocedástico).",
        "Simulada: pd = 0,2 + 0,05·vendas + u, dp(u) = 0,012·vendas; semente 2024.",
        [11],
        {"vendas": ("Vendas", "R$ mi"), "pd": ("Gasto em P&D", "R$ mi")},
        pd.DataFrame({"vendas": vendas, "pd": pdg}),
    )

    # Cap. 12: erros AR(1).
    rng = np.random.default_rng(12)
    T = 50
    u, e = np.zeros(T), rng.normal(0, 1, T)
    for t in range(1, T):
        u[t] = 0.7 * u[t - 1] + e[t]
    x = 20 + 0.4 * np.arange(T) + rng.normal(0, 2, T)
    nova(
        "serie_ar1",
        "didaticos",
        "Série temporal com erros AR(1).",
        "Simulada: y = 10 + 1,5x + u, u_t = 0,7u_(t-1) + e_t; semente 12.",
        [12],
        {"y": ("Variável dependente", "—"), "x": ("Regressor", "—")},
        pd.DataFrame({"y": 10 + 1.5 * x + u, "x": x}),
    )

    # Cap. 13: teste J (consumo e renda).
    rng = np.random.default_rng(7)
    T = 40
    renda = 100 + np.cumsum(rng.normal(2, 3, T))
    cons = np.zeros(T)
    cons[0] = 70
    for t in range(1, T):
        cons[t] = 10 + 0.5 * renda[t] + 0.2 * cons[t - 1] + rng.normal(0, 1.5)
    nova(
        "consumo_renda_serie",
        "didaticos",
        "Consumo e renda em 40 períodos (teste J).",
        "Simulada: C_t = 10 + 0,5Y_t + 0,2C_(t-1) + e, e ~ N(0; 1,5²); semente 7.",
        [13],
        {"consumo": ("Consumo", "R$ bi"), "renda": ("Renda", "R$ bi")},
        pd.DataFrame({"consumo": cons, "renda": renda}),
    )

    # Cap. 15: aprovação (logit).
    rng = np.random.default_rng(15)
    n = 300
    nota = np.round(rng.uniform(4, 10, n), 1)
    p = 1 / (1 + np.exp(-(-6 + 0.9 * nota)))
    nova(
        "aprovacao_selecao",
        "didaticos",
        "Aprovação em processo seletivo e nota de 300 candidatos.",
        "Simulada: P(aprov) = logística(-6 + 0,9·nota); semente 15.",
        [15],
        {"aprov": ("1 se aprovado", "0/1"), "nota": ("Nota na prova", "pontos (0-10)")},
        pd.DataFrame({"aprov": rng.binomial(1, p), "nota": nota}),
    )

    # Cap. 16: painel com efeito individual correlacionado com X.
    rng = np.random.default_rng(16)
    N, T = 50, 8
    a = rng.normal(0, 1.3, N)
    linhas = []
    for i in range(N):
        for t in range(T):
            x = 5 + 0.3 * a[i] + rng.normal(0, 1.5)
            y = 3 + 0.5 * x + a[i] + rng.normal(0, 1)
            linhas.append((i + 1, t + 1, y, x))
    nova(
        "painel_simulado",
        "didaticos",
        "Painel de 50 unidades em 8 períodos (EF × EA).",
        "Simulada: y = 3 + 0,5x + a_i + e, a_i ~ N(0; 1,3²), x = 5 + 0,3a_i + N(0; 1,5²); "
        "semente 16.",
        [16],
        {
            "unidade": ("Unidade", "1 a 50"),
            "periodo": ("Período", "1 a 8"),
            "y": ("Variável dependente", "—"),
            "x": ("Regressor", "—"),
        },
        pd.DataFrame(linhas, columns=["unidade", "periodo", "y", "x"]),
    )

    # Cap. 17: Koyck (vendas e propaganda) e Granger.
    rng = np.random.default_rng(17)
    T = 200
    A = np.zeros(T)
    A[0] = 10
    for t in range(1, T):
        A[t] = 2 + 0.8 * A[t - 1] + rng.normal(0, 1.5)
    u = rng.normal(0, 1, T)
    V = np.zeros(T)
    V[0] = 40
    for t in range(1, T):
        V[t] = 10 * (1 - 0.6) + 0.4 * A[t] + 0.6 * V[t - 1] + u[t] - 0.6 * u[t - 1]
    nova(
        "vendas_propaganda",
        "didaticos",
        "Vendas e propaganda em 200 períodos (Koyck).",
        "Simulada: V_t = 4 + 0,4A_t + 0,6V_(t-1) + u_t - 0,6u_(t-1); semente 17.",
        [17],
        {"vendas": ("Vendas", "R$ mil"), "propaganda": ("Gasto com propaganda", "R$ mil")},
        pd.DataFrame({"vendas": V, "propaganda": A}),
    )
    rng = np.random.default_rng(171)
    T = 120
    xg, yg = np.zeros(T), np.zeros(T)
    for t in range(2, T):
        xg[t] = 0.5 * xg[t - 1] + rng.normal()
        yg[t] = 0.4 * yg[t - 1] + 0.3 * xg[t - 1] + 0.2 * xg[t - 2] + rng.normal()
    nova(
        "granger_xy",
        "didaticos",
        "Duas séries em que x precede y (causalidade de Granger).",
        "Simulada: x AR(1); y_t = 0,4y_(t-1) + 0,3x_(t-1) + 0,2x_(t-2) + e; semente 171.",
        [17],
        {"y": ("Série y", "—"), "x": ("Série x", "—")},
        pd.DataFrame({"y": yg, "x": xg}),
    )

    # Caps. 19-20: oferta e demanda simultâneas.
    rng = np.random.default_rng(19)
    n = 100
    R, C = rng.normal(50, 10, n), rng.normal(20, 5, n)
    u1, u2 = rng.normal(0, 4, n), rng.normal(0, 4, n)
    P = (90 + R + 4 * C + u1 - u2) / 5
    Q = 100 - 2 * P + R + u1
    nova(
        "oferta_demanda",
        "didaticos",
        "Preço e quantidade de equilíbrio, renda e custo do insumo.",
        "Simulada: demanda Q = 100 - 2P + R + u1; oferta Q = 10 + 3P - 4C + u2; semente 19.",
        [19, 20],
        {
            "Q": ("Quantidade", "unidades"),
            "P": ("Preço", "R$"),
            "R": ("Renda", "R$ mil"),
            "C": ("Custo do insumo", "R$"),
        },
        pd.DataFrame({"Q": Q, "P": P, "R": R, "C": C}),
    )

    # Cap. 20: oferta superidentificada (demanda também depende da riqueza).
    rng = np.random.default_rng(20)
    n = 100
    R, C, W = rng.normal(50, 10, n), rng.normal(20, 5, n), rng.normal(100, 20, n)
    u1, u2 = rng.normal(0, 4, n), rng.normal(0, 4, n)
    P = (90 + R + 0.2 * W + 4 * C + u1 - u2) / 5
    Q = 100 - 2 * P + R + 0.2 * W + u1
    nova(
        "oferta_demanda_riqueza",
        "didaticos",
        "Mercado com demanda deslocada por renda e riqueza (oferta superidentificada).",
        "Simulada: demanda Q = 100 - 2P + R + 0,2W + u1; oferta Q = 10 + 3P - 4C + u2; "
        "semente 20.",
        [20],
        {
            "Q": ("Quantidade", "unidades"),
            "P": ("Preço", "R$"),
            "R": ("Renda", "R$ mil"),
            "W": ("Riqueza", "R$ mil"),
            "C": ("Custo do insumo", "R$"),
        },
        pd.DataFrame({"Q": Q, "P": P, "R": R, "W": W, "C": C}),
    )

    # Cap. 21: passeios aleatórios e cointegração.
    rng = np.random.default_rng(21)
    T = 150
    pa1 = np.cumsum(rng.normal(0, 1, T))
    pa2 = np.cumsum(rng.normal(0, 1, T))
    yc = 2 + 0.8 * pa1 + rng.normal(0, 1, T)
    t = np.arange(T)
    ts = 5 + 0.3 * t + rng.normal(0, 2, T)
    ds = 5 + np.cumsum(0.3 + rng.normal(0, 2, T))
    nova(
        "series_raiz_unitaria",
        "didaticos",
        "Passeios aleatórios, série cointegrada e tendências.",
        "Simulada: pa1, pa2 passeios independentes; y = 2 + 0,8·pa1 + e; TE e DE; semente 21.",
        [21],
        {
            "pa1": ("Passeio aleatório 1", "—"),
            "pa2": ("Passeio aleatório 2", "—"),
            "y": ("Série cointegrada com pa1", "—"),
            "te": ("Tendência estacionária", "—"),
            "de": ("Diferença estacionária", "—"),
        },
        pd.DataFrame({"pa1": pa1, "pa2": pa2, "y": yc, "te": ts, "de": ds}),
    )

    # Cap. 22: AR(2), VAR e ARCH.
    rng = np.random.default_rng(13)
    T = 150
    y = np.zeros(T)
    e = rng.normal(0, 1, T)
    for t in range(2, T):
        y[t] = 0.5 * y[t - 1] + 0.3 * y[t - 2] + e[t]
    nova(
        "serie_ar2",
        "didaticos",
        "Série AR(2) com média 100.",
        "Simulada: y_t = 0,5y_(t-1) + 0,3y_(t-2) + e_t, somada a 100; semente 13.",
        [22],
        {"y": ("Série", "—")},
        pd.DataFrame({"y": 100 + y}),
    )
    rng = np.random.default_rng(22)
    T = 200
    Yv = np.zeros((T, 2))
    for t in range(1, T):
        Yv[t] = np.array([[0.5, 0.2], [0.1, 0.4]]) @ Yv[t - 1] + rng.normal(0, 1, 2)
    nova(
        "var_bivariado",
        "didaticos",
        "Duas séries geradas por um VAR(1).",
        "Simulada: VAR(1) com A = [[0,5; 0,2]; [0,1; 0,4]]; semente 22.",
        [22],
        {"y1": ("Série 1", "—"), "y2": ("Série 2", "—")},
        pd.DataFrame({"y1": Yv[:, 0], "y2": Yv[:, 1]}),
    )
    rng = np.random.default_rng(23)
    T = 500
    r = np.zeros(T)
    s2 = np.zeros(T)
    s2[0] = 1
    for t in range(1, T):
        s2[t] = 0.2 + 0.6 * r[t - 1] ** 2
        r[t] = np.sqrt(s2[t]) * rng.normal()
    nova(
        "retornos_arch",
        "didaticos",
        "Retornos com volatilidade ARCH(1).",
        "Simulada: s²_t = 0,2 + 0,6r²_(t-1); r_t = s_t·e_t; semente 23.",
        [22],
        {"r": ("Retorno", "%")},
        pd.DataFrame({"r": r}),
    )


_simuladas()


def csv(df: pd.DataFrame) -> str:
    """CSV em UTF-8 com precisão total (repr) e separador decimal ponto."""
    buf = io.StringIO()
    df.to_csv(buf, index=False, lineterminator="\n")
    return buf.getvalue()


def dicionario() -> str:
    L = []
    for b in sorted(BASES, key=lambda b: (b.colecao, min(b.capitulos), b.nome)):
        caps = ", ".join(f"ECO-CH{c:02d}" for c in b.capitulos)
        L += [
            f"### {b.colecao}/{b.nome}.csv",
            "",
            f"- **Coleção:** {'didática' if b.colecao == 'didaticos' else 'tabela do livro'}",
            f"- **Descrição:** {b.descricao}",
            f"- **Origem:** {b.origem}",
            f"- **Observações:** {len(b.df)}",
            f"- **Usada em:** {caps}",
            "",
            "| Variável | Descrição | Unidade | Tipo |",
            "|---|---|---|---|",
        ]
        for col, (desc, un) in b.variaveis.items():
            serie = b.df[col]
            tipo = (
                "inteiro"
                if pd.api.types.is_integer_dtype(serie)
                else "real"
                if pd.api.types.is_float_dtype(serie)
                else "texto"
            )
            L.append(f"| `{col}` | {desc} | {un} | {tipo} |")
        L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    alvos = {DADOS / b.colecao / f"{b.nome}.csv": csv(b.df) for b in BASES}
    leia = DADOS / "README.md"
    txt = leia.read_text(encoding="utf-8")
    i, f = txt.index(INI) + len(INI), txt.index(FIM)
    alvos[leia] = txt[:i] + "\n\n" + dicionario() + "\n" + txt[f:]
    difs = [p for p, s in alvos.items() if not p.exists() or p.read_text(encoding="utf-8") != s]
    if args.check:
        for p in difs:
            print(f"desatualizado: {p.relative_to(RAIZ)}")
        return 1 if difs else 0
    for p in difs:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(alvos[p], encoding="utf-8")
    print(f"{len(BASES)} bases; {len(difs)} arquivo(s) atualizado(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
