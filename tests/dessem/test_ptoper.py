import io

from idessem.dessem.modelos.ptoper import PTOPER
from idessem.dessem.ptoper import Ptoper


def test_ptoper_roundtrip():
    conteudo = (
        "&   PONTO DE OPERACAO\n"
        "PTOPER USIT    86 GERA   14  0 0 F           175.00\n"
        "PTOPER USIT    15 GERA   14  0 0 F           204.00\n"
    )
    p1 = Ptoper.read(conteudo)
    r = p1.ptoper(tipo_entidade="USIT", codigo_entidade=86, variavel="GERA")
    assert isinstance(r, PTOPER)
    assert r.dia_inicial == 14
    assert r.dia_final == "F"
    assert r.valor == 175.00
    assert p1.ptoper(codigo_entidade=999) is None

    df = p1.ptoper(df=True)
    assert df is not None and len(df) == 2

    buf = io.StringIO()
    p1.write(buf)
    p2 = Ptoper.read(buf.getvalue())
    assert p1 == p2
