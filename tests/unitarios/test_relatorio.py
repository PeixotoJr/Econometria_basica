import math

from econometria.relatorio import num


def test_num():
    assert num(0.72409, 4) == "0,7241"
    assert num(-11.3712, 2) == "-11,37"
    assert num(108.3, 1) == "108,3"
    assert num(math.nan) == "nan"


def test_num_independe_do_ruido_de_ponto_flutuante():
    # 7,675 calculado em processadores diferentes: 7,674999... ou 7,675000...
    assert num(7.674999999999997, 2) == num(7.675000000000003, 2) == "7,68"
    assert num(0.05595, 4) == "0,0560"
    assert num(-0.0001, 2) == "0,00"
    assert num(float("inf"), 2) == "inf"
