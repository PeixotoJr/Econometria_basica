import subprocess
import sys
from pathlib import Path

import validar_estrutura

RAIZ = Path(__file__).resolve().parents[2]


def test_estrutura_e_links():
    erros = validar_estrutura.validar()
    assert erros == [], "\n".join(erros)


def test_readmes_gerados_atualizados():
    r = subprocess.run(
        [sys.executable, str(RAIZ / "scripts" / "gerar_readmes.py"), "--check"],
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, r.stdout + r.stderr


def test_ancora_estilo_github():
    assert validar_estrutura.ancora("3.2 Uso de inteligência artificial") == (
        "32-uso-de-inteligência-artificial"
    )
    assert validar_estrutura.ancora("Navegação por capítulo") == "navegação-por-capítulo"


def test_validador_detecta_link_quebrado(tmp_path, monkeypatch):
    (tmp_path / "a.md").write_text("[x](nao-existe.md) e [y](#titulo)\n\n# Outro\n")
    monkeypatch.setattr(validar_estrutura, "RAIZ", tmp_path)
    erros = validar_estrutura.checar_links()
    assert any("link quebrado" in e for e in erros)
    assert any("âncora inexistente" in e for e in erros)


def test_tabela_do_livro_nao_listada_e_recusada(tmp_path, monkeypatch):
    (tmp_path / "dados" / "livro").mkdir(parents=True)
    (tmp_path / "dados" / "livro" / "README.md").write_text("`tabela_1.csv`")
    (tmp_path / "dados" / "livro" / "tabela_1.csv").write_text("a\n1\n")
    (tmp_path / "dados" / "livro" / "capitulo.pdf").write_text("x")
    monkeypatch.setattr(validar_estrutura, "RAIZ", tmp_path)
    erros = validar_estrutura.checar_terceiros()
    assert erros == ["material de terceiros não autorizado: dados/livro/capitulo.pdf"]
