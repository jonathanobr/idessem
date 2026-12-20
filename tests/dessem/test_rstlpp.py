import io

from idessem.dessem.modelos.rstlpp import ADICRS, PARAM, RESLPP, RSTSEG, VPARM
from idessem.dessem.rstlpp import Rstlpp


def test_rstlpp_roundtrip_2019_e_2026():
    conteudo = (
        "RSTSEG RNE       1 1 403 RELE    427 RECEBIMENTO NORDESTE - EXP_N\n"
        "ADICRS RNE       1 1 403 RELE    908 RECEBIMENTO NORDESTE - G1\n"
        "RSTSEG FNS       2  9007 DREF   9042 FNS FXGTR FXGET\n"
        "PARAM    1 CARGA    NE\n"
        "VPARM    1  1         0     10500\n"
        "RESLPP    1 1 1     0.0000    5000.00     0.0000\n"
    )
    r1 = Rstlpp.read(conteudo)

    rs1 = r1.rstseg(codigo_restricao=1)
    rs2 = r1.rstseg(codigo_restricao=2)
    assert isinstance(rs1, RSTSEG) and rs1.flag_tipo == 1
    assert rs1.codigo_dref == 403
    assert isinstance(rs2, RSTSEG) and rs2.flag_tipo is None
    assert rs2.codigo_dref == 9007

    ad = r1.adicrs(codigo_restricao=1)
    assert isinstance(ad, ADICRS) and ad.identificador == "908"

    p = r1.param(codigo_restricao=1)
    assert isinstance(p, PARAM) and p.identificador_parametro == "NE"

    vp = r1.vparm(codigo_restricao=1, indice_faixa=1)
    assert isinstance(vp, VPARM) and vp.limite_superior_1 == 10500.0

    lp = r1.reslpp(codigo_restricao=1, indice_faixa=1, indice_corte=1)
    assert isinstance(lp, RESLPP) and lp.coeficiente_linear == 5000.0

    buf = io.StringIO()
    r1.write(buf)
    r2 = Rstlpp.read(buf.getvalue())
    assert r1 == r2
