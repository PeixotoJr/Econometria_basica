# Modelo de exemplo de capítulo

`exemplo_modelo.py` é o ponto de partida de um novo `python/capitulos/capNN/exemplo.py`.

1. Copie para `python/capitulos/capNN/exemplo.py` e preencha os campos «».
2. Ponha em `resultados()` **todos** os números que irão para os slides.
3. Gere o notebook e o README: `python scripts/gerar_exemplos.py NN`.
4. Registre os números exibidos nos slides: `python scripts/sugerir_valores.py NN` e,
   depois de revisar, `python scripts/sugerir_valores.py --gravar`.
5. Rode `pytest tests/reprodutibilidade tests/notebooks`.

O arquivo usa células no formato *percent* (`# %%`), que o VS Code, o Spyder e o
JupyterLab (com jupytext) reconhecem.
