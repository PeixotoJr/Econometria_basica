"""Localização e carregamento das bases de dados do curso.

As bases ficam em ``dados/`` na raiz do repositório:

- ``dados/didaticos/``: bases criadas ou simuladas para o curso;
- ``dados/publicos/``: dados públicos com fonte e data de coleta;
- ``dados/livro/``: tabelas do livro obtidas legalmente pelo aluno (não versionadas).

A raiz pode ser redefinida pela variável de ambiente ``ECONOMETRIA_DADOS``.
"""

from __future__ import annotations

import os
from pathlib import Path

import pandas as pd

COLECOES = ("didaticos", "publicos", "livro")


def raiz_dados() -> Path:
    """Devolve o diretório ``dados/`` do repositório.

    Retorna
    -------
    pathlib.Path
        ``$ECONOMETRIA_DADOS`` se definida; caso contrário, ``<repositório>/dados``.
    """
    ambiente = os.environ.get("ECONOMETRIA_DADOS")
    if ambiente:
        return Path(ambiente)
    return Path(__file__).resolve().parents[2] / "dados"


def caminho(nome: str, colecao: str = "didaticos") -> Path:
    """Caminho do arquivo CSV de uma base.

    Parâmetros
    ----------
    nome : str
        Nome da base, com ou sem a extensão ``.csv``.
    colecao : {"didaticos", "publicos", "livro"}
        Subdiretório de ``dados/``.

    Retorna
    -------
    pathlib.Path
    """
    if colecao not in COLECOES:
        raise ValueError(f"coleção inválida: {colecao!r}; use uma de {COLECOES}")
    arquivo = nome if nome.endswith(".csv") else f"{nome}.csv"
    return raiz_dados() / colecao / arquivo


def listar(colecao: str = "didaticos") -> list[str]:
    """Lista as bases disponíveis em uma coleção (nomes sem extensão)."""
    pasta = caminho("x", colecao).parent
    if not pasta.is_dir():
        return []
    return sorted(p.stem for p in pasta.glob("*.csv"))


def carregar(nome: str, colecao: str = "didaticos", **kwargs) -> pd.DataFrame:
    """Lê uma base de ``dados/`` como ``DataFrame``.

    Parâmetros
    ----------
    nome : str
        Nome da base (por exemplo, ``"salario_educacao"``).
    colecao : {"didaticos", "publicos", "livro"}
        Subdiretório de ``dados/``.
    **kwargs
        Repassados a :func:`pandas.read_csv`.

    Retorna
    -------
    pandas.DataFrame

    Exceções
    --------
    FileNotFoundError
        Se a base não existir. Para ``colecao="livro"``, a mensagem explica que
        o arquivo deve ser obtido legalmente pelo aluno.
    """
    arq = caminho(nome, colecao)
    if not arq.exists():
        dica = (
            " As tabelas do livro não são distribuídas: veja dados/livro/README.md."
            if colecao == "livro"
            else f" Bases disponíveis: {listar(colecao) or 'nenhuma'}."
        )
        raise FileNotFoundError(f"base não encontrada: {arq}.{dica}")
    return pd.read_csv(arq, **kwargs)
