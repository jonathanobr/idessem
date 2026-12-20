import io

from idessem.dessem.simul import Simul


def test_simul_roundtrip():
    conteudo = (
        "    14 00 0  04  2026 1\n"
        "DISC\n"
        "    14 00 0    1.00 1\n"
        "    14 01 0    1.00 1\n"
        "FIM\n"
        "VOLI\n"
        "     6   FURNAS             75.50\n"
        "FIM\n"
        "OPER\n"
        "     6 H FURNAS        14 00 0 14 02 0 1     500.00 1      10.00    120.00\n"
        "FIM\n"
    )
    s1 = Simul.read(conteudo)
    assert s1.cabecalho is not None
    assert s1.cabecalho["ano_inicial"] == 2026
    assert s1.disc is not None and len(s1.disc) == 2
    assert s1.voli is not None and s1.voli.at[0, "codigo_usina"] == 6
    assert s1.oper is not None and s1.oper.at[0, "vazao_natural"] == 500.00

    buf = io.StringIO()
    s1.write(buf)
    s2 = Simul.read(buf.getvalue())
    assert s1 == s2
