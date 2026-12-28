# Python

| Pasta | Conteúdo |
|---|---|
| [`econometria/`](econometria/__init__.py) | Pacote reutilizável: `dados`, `estimacao`, `diagnostico`, `graficos`, `relatorio` |
| [`capitulos/`](capitulos/README.md) | 22 exemplos, um por capítulo: `exemplo.py`, `exemplo.ipynb`, `README.md` |
| `notebooks/` | Notebooks temáticos que combinam vários capítulos (em desenvolvimento) |

Instalação, a partir da raiz do repositório:

```bash
pip install -r requirements.txt
pip install -e .
```

Uso do pacote:

```python
from econometria import dados, diagnostico, estimacao

d = dados.carregar("tabela_3_2_salario_educacao", colecao="livro")
r = estimacao.mqo_simples(d["educ"], d["salario"])
print(r.beta2_hat, r.ep_beta2, r.r2)
```

Todos os exemplos têm a função `resultados()`, que devolve os números exibidos nos slides; `tests/reprodutibilidade/` confere 593 desses números contra o texto dos `.tex`.
