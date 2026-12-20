import io

from idessem.dessem.curvtviag import Curvtviag
from idessem.dessem.modelos.curvtviag import CURVTV


def test_curvtviag_roundtrip():
    conteudo = (
        "&Mnem   MONT  JUS  T          hora     %acum\n"
        "CURVTV    66    1  S             1        10\n"
        "CURVTV    66    1  S             2        21\n"
    )
    c1 = Curvtviag.read(conteudo)
    regs = c1.curvtv(codigo_usina_montante=66, tipo_elemento_jusante="S")
    assert isinstance(regs, list) and len(regs) == 2
    assert isinstance(regs[0], CURVTV)
    assert regs[0].hora == 1
    assert regs[0].percentual_acumulado == 10.0

    buf = io.StringIO()
    c1.write(buf)
    c2 = Curvtviag.read(buf.getvalue())
    assert c1 == c2
