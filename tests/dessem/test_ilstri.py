import io

import pandas as pd

from idessem.dessem.ilstri import Ilstri


def test_ilstri_roundtrip_colunas_esparsas():
    conteudo = (
        "&XX XXXXXX XXXXXX XXXXXX XXXXXX\n"
        "NIV 323.0  323.5  324.0  324.5\n"
        "  1 52.0   58.0   64.0   70.0\n"
        "325        657.0  747.0  842.0\n"
        "350               748.0  844.0\n"
        "&\n"
        "NOR   0.0  382.0  563.0  718.0\n"
        "MAX 570.0  636.0  716.0  778.0\n"
    )
    i1 = Ilstri.read(conteudo)
    tab = i1.tabela
    assert tab is not None
    assert list(tab.index) == [1, 325, 350]
    assert tab.at[1, 323.0] == 52.0
    assert pd.isna(tab.at[325, 323.0])
    assert tab.at[325, 323.5] == 657.0
    assert pd.isna(tab.at[350, 323.5])
    assert tab.at[350, 324.0] == 748.0
    assert i1.vazao_normal is not None and len(i1.vazao_normal) == 4
    assert i1.vazao_maxima is not None and len(i1.vazao_maxima) == 4

    buf = io.StringIO()
    i1.write(buf)
    i2 = Ilstri.read(buf.getvalue())
    assert i1 == i2
