# Registro de alterações

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). As versões são organizadas por semestre letivo: `AAAA.S.N` (ano, semestre, revisão).

## [Não publicado]

## [2027.1.0] — 2026-12-28

### Adicionado

- Publicação em <https://github.com/PeixotoJr/Econometria_basica> e do portal em <https://peixotojr.github.io/Econometria_basica/>.
- Selos dos workflows no README, links para Colab e Binder nas páginas e READMEs dos capítulos, `repository-code` e `url` no `CITATION.cff`.
- `docs/entrega.md`: relatório de entrega (componentes, testes, compilação, Actions, Pages, instruções de atualização, pendências e limitações).
- Notebooks funcionam fora do repositório (Colab): a primeira célula baixa uma cópia do repositório e, nos Caps. 16, 17 e 20, instala o `linearmodels`.

### Corrigido

- Workflow Python: instala `poppler-utils` (`pdftotext`), ausente no *runner*.
- `gerar_referencias.py --check`: comparação numérica com tolerância relativa de 10⁻⁸ (o BLAS do *runner* muda os últimos dígitos).
- `relatorio.num`: arredondamento "metade para cima" sem ruído de ponto flutuante, igual em qualquer processador. Muda dois números da saída esperada: Cap. 9, coeficiente de D3 de 7,67 para 7,68 (agora igual ao slide); Cap. 4, taxa de rejeição de 0,0559 para 0,0560.
- Cap. 3: a saída não imprime mais a diferença de ordem 10⁻¹⁶ entre as fórmulas do livro e o statsmodels.

## [2027.1.0-fase4] — 2026-12-28

### Adicionado

- GitHub Actions: `test-python.yml` (ruff, geradores, estrutura, 22 scripts, pytest e 22 notebooks), `build-beamer.yml` (22 aulas e 2 decks; PDFs como artefato), `test-laboratorios.yml` (arquivos essenciais, ESLint, cálculos contra referências, interface no Chrome) e `deploy-pages.yml` (gera, valida e publica o portal).
- Dependabot para as versões das ações; `docs/automacao.md` com a configuração e o registro dos testes dos workflows (actionlint e `act`).
- `compilar_beamer.py`: opção `--artefatos`, anotações `::error`/`::warning` e tabela-resumo no GitHub Actions; `Overfull \hbox` abaixo de 1 pt deixa de ser relatado.
- `gerar_site.py`: opções `--repositorio` e `--branch` (links para Colab e Binder gerados no próprio workflow); selos dos workflows no README quando `scripts/config.json` estiver preenchido.
- `ui.mjs`: opção `--raiz` para testar os laboratórios dentro do portal gerado.

### Corrigido

- Linhas largas demais (Overfull \hbox de 3,5–3,8 pt) no Cap. 15 (modelo de Poisson) e no deck completo (ANOVA, Cap. 5).

## [2027.1.0-fase3] — 2026-12-28

### Adicionado

- 17 laboratórios interativos em `laboratorios/modulos/` (MQO, distribuição amostral, IC e testes, formas funcionais, regressão múltipla, binárias, multicolinearidade, heterocedasticidade, autocorrelação, viés de omissão, Gauss-Newton, logit/probit, painel, Koyck, simultaneidade, raiz unitária, ARIMA), com execução passo a passo, pausa, reinício e controle de velocidade.
- Biblioteca comum `econ.js` (cálculos), `grafico.js` (canvas) e `ui.js` (controles acessíveis); KaTeX 0.16.11 incluído localmente (MIT), sem dependência de CDN.
- Validação dos cálculos contra statsmodels, SciPy e linearmodels (`tests/laboratorios/`), teste de interface em Chrome sem interface e ESLint (`package.json`).
- Portal estático: `scripts/gerar_site.py` gera `_site/` com 11 áreas e 22 páginas de capítulo; `scripts/validar_site.py` verifica links, âncoras e requisitos básicos de acessibilidade.
- Modelo de laboratório em `templates/laboratorios/`.
- `markdown==3.7` em `requirements.txt` (gerador do portal).

### Alterado

- Títulos dos exercícios resolvidos preservam o conteúdo das fórmulas (por exemplo, "tendência linear × log-lin").
- `validar-projeto.sh` inclui os geradores dos laboratórios, o portal e os testes em JavaScript.

## [2027.1.0-fase2] — 2026-12-28

### Adicionado

- 22 aulas completas (`.tex` e `.pdf`) em `aulas/<parte>/<capítulo>/slides/`, com o par de frames dos exercícios resolvidos (enunciado; enunciado e resolução).
- Decks do projeto: completo (2 slides por capítulo) e de síntese (1 slide por capítulo), em `slides/`.
- 22 exemplos em Python (`python/capitulos/capNN/exemplo.py`), com notebook e README gerados; cada um expõe `resultados()`.
- 33 bases de dados em `dados/` (29 didáticas, 4 tabelas do livro) e dicionário gerado por `scripts/gerar_bases.py`; as simuladas são reproduzidas pela semente.
- Testes de reprodutibilidade: 593 números dos slides conferidos contra a saída do código; testes de execução dos scripts e notebooks.
- Exercícios por capítulo (com páginas no PDF), atividades de nível 3, índice de gabaritos.
- Modelos de aula Beamer, de exemplo Python e de exercício.
- Scripts `compilar_beamer.py`, `gerar_bases.py`, `gerar_exemplos.py`, `gerar_exercicios.py`, `sugerir_valores.py` e `executar-exemplos.sh`.

### Alterado

- Tabelas 2.1, 2.4, 3.2 e 10.5 do livro incluídas em `dados/livro/` com citação, por decisão do professor responsável (antes: não distribuídas).
- Pacote `econometria`: novo módulo `relatorio` (números com vírgula decimal).

### Corrigido (números dos slides que não batiam com o código)

- Cap. 8: o teste de Chow passou a usar a base `poupanca_renda`, com os dados do gráfico do slide (os números do slide estavam certos; a base de origem não estava no projeto).
- Cap. 13: $\ln$ CIA do modelo cúbico: 1,87 → **1,86** (0,8 + ln 2,90 = 1,8647).
- Cap. 16: $R^2$ do MQO empilhado: 0,44 → **0,43** (aula e deck completo). Exemplo do painel simulado refeito com processo gerador documentado (semente 16): novos valores de empilhado, EF, EA, componentes da variância, $\theta$, Hausman (59,7 → **20,8**, com a mesma estimativa de $\sigma_u^2$ nas duas variâncias, o que garante $H\ge0$) e Mundlak (4,24 → **4,56**). O código original não estava disponível para reprodução.
- Cap. 20: exemplo da oferta superidentificada refeito com base simulada documentada (semente 20): MQI via $R$ e via $W$, MQ2E e Sargan atualizados.
- Cap. 21: $\tau$ do passeio aleatório: −0,58 → **−0,57** (duas ocorrências).

## [2027.1.0-fase1] — 2026-12-28

### Adicionado

- Arquitetura de diretórios: `aulas/` (22 capítulos em 4 partes), `slides/`, `python/`, `dados/`, `laboratorios/`, `exercicios/`, `projetos/`, `avaliacoes/`, `templates/`, `tests/`, `scripts/`, `site/`, `docs/`.
- README principal e READMEs dos 22 capítulos (`ECO-CH01` a `ECO-CH22`), gerados de `aulas/capitulos.json`.
- Documentação: plano de ensino, objetivos de aprendizagem, metodologia, notação, referências e FAQ.
- Governança: LICENSE (MIT), LICENSE-CONTEUDO.md (CC BY-NC-SA 4.0 e materiais de terceiros), CONTRIBUTING, Código de Conduta, CITATION.cff.
- Ambiente Python: `pyproject.toml` (ruff, pytest) e `requirements.txt` com versões fixadas e testadas em Python 3.11.
- Pacote `econometria` (dados, diagnóstico, gráficos) com testes unitários.
- Modelos de *issue* e de *pull request*.
- Scripts `gerar_readmes.py` e `validar_estrutura.py`.
