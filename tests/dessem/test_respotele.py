import io

from idessem.dessem.modelos.respotele import REPE
from idessem.dessem.respotele import Respotele


def test_respotele_roundtrip():
    conteudo = (
        "&      DREF DI HI F DF HF F Valor\n"
        "REPE 1  403 13  0 0 13  0 1     397.44\n"
        "REPE 1  403 13  0 1 13  1 0     391.88\n"
    )
    r1 = Respotele.read(conteudo)
    regs = r1.repe(codigo_restricao=403, tipo_restricao=1)
    assert isinstance(regs, list) and len(regs) == 2
    assert isinstance(regs[0], REPE)
    assert regs[0].dia_inicial == 13
    assert regs[0].meia_hora_final == 1
    assert regs[0].reserva_minima == 397.44

    buf = io.StringIO()
    r1.write(buf)
    r2 = Respotele.read(buf.getvalue())
    assert r1 == r2
