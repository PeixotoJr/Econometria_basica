# Python

| Pasta | Conteúdo |
|---|---|
| `econometria/` | Pacote reutilizável: `dados`, `estimacao`, `diagnostico`, `graficos` |
| `capitulos/capNN/` | Um diretório por capítulo: `README.md`, `exemplo.py`, `exemplo.ipynb` |
| `notebooks/` | Notebooks temáticos que combinam vários capítulos |

Instalação do pacote em modo editável, a partir da raiz do repositório:

```bash
pip install -r requirements.txt
pip install -e .
```

Uso:

```python
from econometria import dados, diagnostico, estimacao

r = estimacao.mqo_simples([1, 2, 3, 4], [2, 4, 5, 8])
print(r.beta2_hat, r.ep_beta2, r.r2)
```

O pacote já está implementado e testado (`tests/unitarios/`). Os exemplos por capítulo e os notebooks estão em desenvolvimento (Fase 2).
