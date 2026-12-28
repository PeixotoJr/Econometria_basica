# Testes

| Pasta | Verifica | Marcador |
|---|---|---|
| `unitarios/` | Pacote `econometria`, inclusive casos extremos (colinearidade perfeita, $n<k$, variância nula de X, valores ausentes) | — |
| `validacao/` | Estrutura do repositório, links e âncoras dos Markdown, READMEs gerados atualizados | — |
| `reprodutibilidade/` | 593 números dos slides = saída de `resultados()` de cada exemplo, com tolerância de meia unidade na última casa exibida; e o número continua no `.tex` | `reprodutibilidade` |
| `laboratorios/` | `econ.js` contra statsmodels/SciPy/linearmodels (`npm test`); os 17 laboratórios num Chrome sem interface, com números conferidos (`npm run test:ui`) | — (Node.js) |
| `notebooks/` | Os 22 scripts executam; notebooks e READMEs sincronizados com os scripts; execução integral dos 22 notebooks | `lento` (só a execução dos notebooks) |

```bash
pytest                         # tudo, exceto os testes marcados como lentos
pytest -m lento                # executa os 22 notebooks (cerca de 2 minutos)
pytest -m reprodutibilidade    # só os números dos slides
npm ci && npm test             # biblioteca dos laboratórios (Node.js 20+)
npm run test:ui                # laboratórios no navegador (CHROME=/caminho/do/chrome)
```

Os valores de referência dos laboratórios (`laboratorios/referencias.json`) são gerados por `python tests/laboratorios/gerar_referencias.py`.

Para atualizar `reprodutibilidade/valores_slides.json` depois de alterar um exemplo ou um slide, use `python scripts/sugerir_valores.py NN` (mostra as correspondências) e `python scripts/sugerir_valores.py --gravar` (regrava o arquivo; revise o diff).
