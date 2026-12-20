import io

from idessem.libs.indice import IndiceLibs


def test_indice_libs_2_e_3_colunas_roundtrip():
    conteudo = (
        "& arquivo indice\n"
        "     HIDRELETRICA-CADASTRO-RESERVATORIO-CURVAJUSANTE   ;pol   ;polinjus.csv\n"
        "RESTRICAO-ELETRICA-ESPECIAL;lib_restricao-eletrica-especial.csv\n"
    )
    i1 = IndiceLibs.read(conteudo)
    df = i1.indices
    assert df is not None and len(df) == 2
    assert (
        df.at[0, "mnemonico"]
        == "HIDRELETRICA-CADASTRO-RESERVATORIO-CURVAJUSANTE"
    )
    assert df.at[0, "descricao"] == "pol"
    assert df.at[0, "arquivo"] == "polinjus.csv"
    assert df.at[1, "mnemonico"] == "RESTRICAO-ELETRICA-ESPECIAL"
    assert df.at[1, "descricao"] == ""
    assert df.at[1, "arquivo"] == "lib_restricao-eletrica-especial.csv"

    buf = io.StringIO()
    i1.write(buf)
    i2 = IndiceLibs.read(buf.getvalue())
    assert i1 == i2
