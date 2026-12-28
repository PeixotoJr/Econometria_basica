# Registro de alterações

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). As versões são organizadas por semestre letivo: `AAAA.S.N` (ano, semestre, revisão).

## [Não publicado]

### Planejado

- Fase 2: migração dos slides dos 22 capítulos, extração do código Python para scripts e notebooks, bases didáticas em CSV.
- Fase 3: portal (GitHub Pages) e laboratórios interativos.
- Fases 4 e 5: GitHub Actions, testes de reprodutibilidade e publicação.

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
