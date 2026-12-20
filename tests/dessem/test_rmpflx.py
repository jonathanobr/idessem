import io

from idessem.dessem.modelos.rmpflx import RMPFLXLIMI, RMPFLXREST
from idessem.dessem.rmpflx import Rmpflx


def test_rmpflx_roundtrip():
    conteudo = (
        "RMPFLX REST  958       5926 1\n"
        "RMPFLX LIMI 14 00 0 15 00 0  958       2400       2400 1\n"
        "RMPFLX LIMI  I       F      9058       2400       2400\n"
    )
    r1 = Rmpflx.read(conteudo)
    rest = r1.rest(codigo_restricao=958, tipo_restricao=1)
    assert isinstance(rest, RMPFLXREST)
    assert rest.valor_inicial == 5926.0

    limi_re = r1.limi(codigo_restricao=958)
    assert isinstance(limi_re, RMPFLXLIMI)
    assert limi_re.dia_inicial == 14
    assert limi_re.dia_final == 15
    assert limi_re.rampa_descida == 2400.0
    assert limi_re.rampa_subida == 2400.0
    assert limi_re.tipo_restricao == 1

    limi_dref = r1.limi(codigo_restricao=9058)
    assert isinstance(limi_dref, RMPFLXLIMI)
    assert limi_dref.dia_inicial == "I"
    assert limi_dref.dia_final == "F"
    assert limi_dref.tipo_restricao is None

    buf = io.StringIO()
    r1.write(buf)
    r2 = Rmpflx.read(buf.getvalue())
    assert r1 == r2
