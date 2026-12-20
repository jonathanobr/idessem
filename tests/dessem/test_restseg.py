import io

from idessem.dessem.modelos.restseg import (
    TABSEGCELULA,
    TABSEGINDICE,
    TABSEGLIMITE,
    TABSEGTABELA,
)
from idessem.dessem.restseg import Restseg


def test_restseg_roundtrip_e_infinito():
    conteudo = (
        "TABSEG INDICE     1 Exportacao Nordeste\n"
        "TABSEG TABELA     1 CONTR  RE     417\n"
        "TABSEG TABELA     1 PARAM  CARGA  NE\n"
        "TABSEG LIMITE     1   INFINITO\n"
        "TABSEG CELULA     1    6800.00 F          0.00     2000.00\n"
        "TABSEG CELULA     1   INFINITO N       2000.00    INFINITO\n"
    )
    r1 = Restseg.read(conteudo)

    idx = r1.indice(codigo_tabela=1)
    assert isinstance(idx, TABSEGINDICE)
    assert idx.descricao == "Exportacao Nordeste"

    tabs = r1.tabela(codigo_tabela=1, tipo_variavel="CONTR")
    assert (
        isinstance(tabs, TABSEGTABELA) and tabs.identificador_entidade == "417"
    )

    lim = r1.limite(codigo_tabela=1)
    assert isinstance(lim, TABSEGLIMITE)
    assert lim.limite_parametro_1 == "INFINITO"

    cels = r1.celula(codigo_tabela=1)
    assert isinstance(cels, list) and len(cels) == 2
    assert isinstance(cels[0], TABSEGCELULA)
    assert cels[0].limite == 6800.00
    assert cels[0].flag_percentual == "F"
    assert cels[1].limite == "INFINITO"
    assert cels[1].parametro_1_superior == "INFINITO"

    buf = io.StringIO()
    r1.write(buf)
    r2 = Restseg.read(buf.getvalue())
    assert r1 == r2
