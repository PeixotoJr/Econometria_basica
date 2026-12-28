# Como contribuir

Contribuições de alunos, monitores e professores são bem-vindas: correções de erros, novos exercícios, bases de dados, melhorias nos laboratórios e no código. Antes de começar, leia o [Código de Conduta](CODE_OF_CONDUCT.md).

## 1. Fluxo de trabalho

1. Abra uma *issue* com o modelo adequado (erro conceitual ou de cálculo, melhoria, novo exercício ou base, problema em laboratório).
2. Faça um *fork* e crie um ramo descritivo: `correcao/cap05-ic-beta2`, `exercicio/cap11-white`, `lab/autocorrelacao-velocidade`.
3. Faça *commits* pequenos, com mensagem no imperativo e em português: `Corrige erro padrão de beta2 no exemplo do Cap. 5`.
4. Rode as verificações locais (seção 6).
5. Abra um *pull request* preenchendo o modelo. Indique os capítulos afetados.

## 2. Padrões de código Python

- Python 3.11 ou superior; estilo PEP 8 verificado com `ruff` (configuração em `pyproject.toml`).
- Nomes de variáveis em português e coerentes com o livro: `renda`, `consumo`, `salario`, `educ`, `beta2_hat`, `residuos`.
- Docstrings em português, no estilo NumPy (seções `Parâmetros`, `Retorna`, `Exemplos`).
- Toda simulação usa semente fixa: `rng = np.random.default_rng(semente)`. Nunca use `np.random.seed` nem o gerador global.
- Nenhum caminho absoluto. Leia dados com `econometria.dados.carregar("nome")` ou por caminho relativo a `dados/`.
- Prefira `statsmodels.api.OLS` e `statsmodels.formula.api.ols`. Use `linearmodels` para painel e variáveis instrumentais.
- Cada exemplo de capítulo tem `exemplo.py` como fonte única; `exemplo.ipynb` e `README.md` são gerados por `scripts/gerar_exemplos.py` (modelo em `templates/notebook/`).

## 3. Notação econométrica

Siga [docs/notacao.md](docs/notacao.md), que reproduz as convenções do Gujarati:

- $Y_i = \beta_1 + \beta_2 X_i + u_i$, com intercepto $\beta_1$ (e não $\beta_0$);
- desvios em minúsculas: $x_i = X_i - \bar{X}$;
- resíduo $\hat{u}_i$, erro $u_i$;
- SQT = SQE + SQR (soma dos quadrados total, explicada e dos resíduos).

Na primeira ocorrência de um termo técnico, escreva o termo em português seguido do termo em inglês em itálico: heterocedasticidade (*heteroskedasticity*).

## 4. Reprodutibilidade dos números

Esta é a regra mais importante do repositório:

> **Nenhum resultado numérico entra em slide, nota ou gabarito sem ter sido produzido pelo código do repositório.**

- Cada `python/capitulos/capNN/exemplo.py` tem a função `resultados()`, que devolve os números usados nos slides.
- `tests/reprodutibilidade/valores_slides.json` registra o texto exato de cada número no `.tex`; o teste exige que o valor calculado, arredondado às casas exibidas, seja esse número (tolerância de meia unidade na última casa) e que ele continue no slide.
- Ao alterar dados, sementes ou versões de bibliotecas, regenere com `python scripts/gerar_exemplos.py`, corrija os slides, rode `python scripts/sugerir_valores.py --gravar` e `pytest -m reprodutibilidade`.
- O *pull request* deve confirmar que os números foram regenerados.

## 5. Documentação de dados

Toda base nova em `dados/` precisa de uma entrada em [dados/README.md](dados/README.md) com:

- nome do arquivo e descrição;
- origem: **didática** (criada/simulada, com o script e a semente) ou **pública** (fonte, URL, data de coleta, licença);
- dicionário: variável, descrição, unidade, tipo;
- número de observações e período ou unidade de corte.

**Não acrescente tabelas do livro** além das quatro já incluídas com citação, nem PDFs protegidos (ver [LICENSE-CONTEUDO.md](LICENSE-CONTEUDO.md) e [dados/livro/README.md](dados/livro/README.md)). Bases novas entram por `scripts/gerar_bases.py`, que também gera o dicionário.

## 6. Verificações antes do pull request

```bash
./scripts/validar-projeto.sh     # estilo, geradores em modo --check, estrutura e pytest
pytest -m lento                  # se você alterou notebooks ou exemplos
python scripts/compilar_beamer.py capNN   # se você alterou slides
```

Se você alterou slides, compile o capítulo e confira que não há `Overfull \vbox` (conteúdo que excede o slide).

Os mesmos testes rodam no GitHub Actions em cada *pull request* (ver [docs/automacao.md](docs/automacao.md)); o *merge* só deve ser feito com todos os workflows aprovados.

## 7. Adicionando conteúdo

| Para adicionar | Onde | Passos |
|---|---|---|
| Capítulo ou seção | `aulas/<parte>/<capNN>/` | Atualize `aulas/capitulos.json` e rode `scripts/gerar_readmes.py`. |
| Exercício | `exercicios/<nivel>/` | Use `templates/exercicios/`; o gabarito vai em `exercicios/gabaritos/`. |
| Base de dados | `dados/didaticos/` ou `dados/publicos/` | CSV em UTF-8 e entrada no dicionário de dados. |
| Laboratório | `laboratorios/modulos/<nome>/` | Use `templates/laboratorios/`; inclua valores de referência calculados com statsmodels. |
