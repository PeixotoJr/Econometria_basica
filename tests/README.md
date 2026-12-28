# Testes

| Pasta | Verifica | Situação |
|---|---|---|
| `unitarios/` | Funções do pacote `econometria`, inclusive casos extremos (colinearidade perfeita, $n<k$, variância nula de X, valores ausentes) | implementado |
| `validacao/` | Estrutura do repositório, links relativos dos Markdown, READMEs gerados atualizados | implementado |
| `reprodutibilidade/` | Números dos slides = saída do código, com tolerância | em desenvolvimento (Fase 2) |
| `notebooks/` | Execução integral dos notebooks | em desenvolvimento (Fase 2) |

Executar:

```bash
pytest                      # tudo
pytest tests/unitarios      # só o pacote
```
