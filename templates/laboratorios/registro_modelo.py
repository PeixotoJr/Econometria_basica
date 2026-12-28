"""Modelo de entrada para a lista LABS de ``scripts/labs_registro.py``."""

MODELO = {
    "slug": "meu-laboratorio",  # pasta em laboratorios/modulos/
    "titulo": "Título curto do laboratório",
    "capitulos": [3],  # capítulos do livro relacionados
    "secoes": "3.1 a 3.3",
    "resumo": "Uma frase para o índice dos laboratórios.",
    "conceito": "<p>Explicação do conceito, com matemática em $...$ (KaTeX).</p>",
    "equacoes": [r"\hat\beta_2=\frac{\sum x_iy_i}{\sum x_i^2}"],
    "graficos": [["g1", "Descrição do gráfico (vira o aria-label do canvas)."]],
    "dados": [],  # nomes de bases de dados/ exportadas para js/dados.js
    "observar": "<ul><li>O que o aluno deve perceber ao mudar os parâmetros.</li></ul>",
}
