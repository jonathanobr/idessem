import io

from idessem.libs.modelos.parque_eolico_equivalente import (
    PeeCad,
    PeeConfigPer,
    PeeGerPerPat,
    PeePotInstPer,
    PeeSubm,
)
from idessem.libs.parque_eolico_equivalente import ParqueEolicoEquivalente


def test_parque_eolico_equivalente_roundtrip():
    conteudo = (
        "PEE-CAD;1;PQ_SECO_Red_PCH\n"
        "PEE-CONFIG-PER;1;1;6;fixo\n"
        "PEE-SUBM;1;1\n"
        "PEE-POT-INST-PER;1;1;6;99999.0\n"
        "PEE-GER-PER-PAT;1;1;1;1;1849.99604\n"
    )
    p1 = ParqueEolicoEquivalente.read(conteudo)

    cad = p1.pee_cad(codigo_pee=1)
    assert isinstance(cad, PeeCad) and cad.nome == "PQ_SECO_Red_PCH"

    cfg = p1.pee_config_per(codigo_pee=1)
    assert isinstance(cfg, PeeConfigPer) and cfg.configuracao == "fixo"

    sub = p1.pee_subm(codigo_pee=1)
    assert isinstance(sub, PeeSubm) and sub.codigo_submercado == "1"

    pot = p1.pee_pot_inst_per(codigo_pee=1)
    assert isinstance(pot, PeePotInstPer) and pot.potencia_instalada == 99999.0

    ger = p1.pee_ger_per_pat(codigo_pee=1, patamar=1)
    assert isinstance(ger, PeeGerPerPat) and ger.geracao == 1849.99604

    buf = io.StringIO()
    p1.write(buf)
    p2 = ParqueEolicoEquivalente.read(buf.getvalue())
    assert p1 == p2
