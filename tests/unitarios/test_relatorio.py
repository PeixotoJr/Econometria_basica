import math

from econometria.relatorio import num


def test_num():
    assert num(0.72409, 4) == "0,7241"
    assert num(-11.3712, 2) == "-11,37"
    assert num(108.3, 1) == "108,3"
    assert num(math.nan) == "nan"
