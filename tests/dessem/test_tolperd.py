import io

from idessem.dessem.tolperd import Tolperd


def test_tolperd_roundtrip():
    conteudo = "NUMBLOC 3\nTOLERANCIA 0.5\nMAXITER 5\nFATOR 1.0\n"
    t1 = Tolperd.read(conteudo)
    assert t1.numero_blocos == 3
    assert t1.tolerancia_mw == 0.5
    assert t1.maximo_iteracoes == 5
    assert t1.fator_perda == 1.0

    t1.tolerancia_mw = 0.25
    buf = io.StringIO()
    t1.write(buf)
    t2 = Tolperd.read(buf.getvalue())
    assert t2.tolerancia_mw == 0.25
    assert t1 == t2
