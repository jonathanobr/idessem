import io

import pandas as pd

from idessem.dessem.rampas import Rampas


def test_rampas_roundtrip_e_potencia_nula():
    conteudo = (
        "RAMP\n"
        "& 1-ANGRA 1\n"
        "&us uni seg  C   T  Potencia   Tempo Flag meia hora\n"
        "  1   1  10  S   A         122     0 1\n"
        "  1   1  10  S   A                 1 0\n"
        "  1   1  10  S   D      517.50     0 1\n"
    )
    r1 = Rampas.read(conteudo)
    df = r1.trajetorias
    assert df is not None
    assert len(df) == 3
    assert df.at[0, "codigo_usina"] == 1
    assert df.at[0, "codigo_unidade"] == 1
    assert df.at[0, "codigo_configuracao"] == 10
    assert df.at[0, "tipo_ciclo"] == "S"
    assert df.at[0, "tipo_trajetoria"] == "A"
    assert df.at[0, "potencia"] == 122.0
    assert df.at[0, "tempo"] == 0
    assert df.at[0, "flag_meia_hora"] == 1
    assert pd.isna(df.at[1, "potencia"])
    assert df.at[2, "tipo_trajetoria"] == "D"
    assert df.at[2, "potencia"] == 517.50

    buf = io.StringIO()
    r1.write(buf)
    r2 = Rampas.read(buf.getvalue())
    assert r1 == r2
