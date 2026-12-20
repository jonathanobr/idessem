import io

from idessem.dessem.infofcf import Infofcf
from idessem.dessem.modelos.infofcf import (
    BENFUT,
    FCFFIX,
    MAPFCFCGTMIN,
    MAPFCFDURPAT,
    MAPFCFSISGNL,
    MAPFCFTVIAG,
)


def test_infofcf_roundtrip():
    conteudo = (
        "MAPFCF  TVIAG     1 156\n"
        "MAPFCF  SISGNL   1   1   2   3\n"
        "MAPFCF  DURPAT   2   1       63.92\n"
        "MAPFCF  CGTMIN   1234.56\n"
        "FCFFIX USIT    86 GTERF    2   1     200.00 Usina termica GNL.\n"
        "BENFUT   1   2     402.61\n"
    )
    f1 = Infofcf.read(conteudo)

    tv = f1.mapfcf_tviag(codigo_usina=156)
    assert isinstance(tv, MAPFCFTVIAG) and tv.indice == 1

    sg = f1.mapfcf_sisgnl(codigo_submercado=1)
    assert isinstance(sg, MAPFCFSISGNL) and sg.numero_patamares == 3

    dp = f1.mapfcf_durpat(lag=2, patamar=1)
    assert isinstance(dp, MAPFCFDURPAT) and dp.duracao == 63.92

    cg = f1.mapfcf_cgtmin()
    assert isinstance(cg, MAPFCFCGTMIN)
    assert cg.custo_geracao_termica_minima == 1234.56

    fx = f1.fcffix(tipo_entidade="USIT", codigo_entidade=86)
    assert isinstance(fx, FCFFIX) and fx.valor == 200.00

    bf = f1.benfut(codigo_submercado=1, estagio=2)
    assert isinstance(bf, BENFUT) and bf.cmo_medio == 402.61

    buf = io.StringIO()
    f1.write(buf)
    f2 = Infofcf.read(buf.getvalue())
    assert f1 == f2
