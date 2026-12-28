import pandas as pd
import pytest

from econometria import dados


@pytest.fixture
def raiz_temporaria(tmp_path, monkeypatch):
    (tmp_path / "didaticos").mkdir()
    (tmp_path / "livro").mkdir()
    pd.DataFrame({"renda": [80, 100], "consumo": [70, 65]}).to_csv(
        tmp_path / "didaticos" / "consumo_renda.csv", index=False
    )
    monkeypatch.setenv("ECONOMETRIA_DADOS", str(tmp_path))
    return tmp_path


def test_carregar(raiz_temporaria):
    df = dados.carregar("consumo_renda")
    assert list(df.columns) == ["renda", "consumo"]
    assert dados.carregar("consumo_renda.csv").shape == (2, 2)


def test_listar(raiz_temporaria):
    assert dados.listar() == ["consumo_renda"]
    assert dados.listar("publicos") == []


def test_base_inexistente(raiz_temporaria):
    with pytest.raises(FileNotFoundError, match="consumo_renda"):
        dados.carregar("nao_existe")


def test_tabela_do_livro_ausente(raiz_temporaria):
    with pytest.raises(FileNotFoundError, match="dados/livro/README.md"):
        dados.carregar("tabela_3_2", colecao="livro")


def test_colecao_invalida():
    with pytest.raises(ValueError, match="coleção inválida"):
        dados.caminho("x", "outra")


def test_raiz_padrao_e_dados_do_repositorio(monkeypatch):
    monkeypatch.delenv("ECONOMETRIA_DADOS", raising=False)
    assert dados.raiz_dados().name == "dados"
    assert (dados.raiz_dados() / "README.md").exists()
