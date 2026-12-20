import io

from idessem.dessem.cotasr11 import CotasR11


def test_cotasr11_roundtrip():
    conteudo = (
        "&d hh m             cotR11\n"
        "&X XX X         XXXXXXXXXX\n"
        "14  0 0              90.00\n"
        "14  0 1              89.92\n"
        "14  1 0              89.83\n"
    )
    c1 = CotasR11.read(conteudo)
    df = c1.cotas
    assert df is not None and len(df) == 3
    assert df.at[0, "dia"] == 14
    assert df.at[0, "hora"] == 0
    assert df.at[0, "meia_hora"] == 0
    assert df.at[0, "cota"] == 90.00
    assert df.at[2, "cota"] == 89.83

    buf = io.StringIO()
    c1.write(buf)
    c2 = CotasR11.read(buf.getvalue())
    assert c1 == c2
