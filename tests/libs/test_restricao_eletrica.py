import io

from idessem.libs.modelos.restricao_eletrica import (
    AliasEletrico,
    AliasEletricoValorPeriodoPatamar,
    ExpressaoEletrica,
    ReFormula,
    ReHorizPer,
    ReLimFormPerPat,
    RestricaoEletricaFormula,
    RestricaoEletricaHorizontePeriodo,
    RestricaoEletricaInequacao,
    RestricaoEletricaLimitesFormulaPeriodoPatamar,
    RestricaoEletricaViolacao,
)
from idessem.libs.restricao_eletrica import RestricaoEletrica


def test_restricao_eletrica_dialetos_e_sentinelas_roundtrip():
    conteudo = (
        "ALIAS-ELETRICO;1;C_AM_cMMGD\n"
        "ALIAS-ELETRICO-VALOR-PERIODO-PATAMAR;1;1;1;1;1756.84\n"
        "EXPRESSAO-ELETRICA;1;FNESE;ener_interc(3,1) - ener_interc(1,3)\n"
        "RESTRICAO-ELETRICA-HORIZONTE-PERIODO;401;1;6\n"
        "RESTRICAO-ELETRICA-FORMULA;401;FPVAR\n"
        "RESTRICAO-ELETRICA-INEQUACAO;401;<=;6300.0\n"
        "RESTRICAO-ELETRICA-VIOLACAO;401;custo;1500.50\n"
        "RESTRICAO-ELETRICA-LIMITES-FORMULA-PERIODO-PATAMAR;401;1;6;NA;-1E+31;6300\n"
        "RE ; 1; ger_usih(285) + ger_usih(287)\n"
        "RE-HORIZ-PER ; 1;2026/11;2026/12\n"
        "RE-LIM-FORM-PER-PAT ; 1; 2026/11; 2026/11; 1; -1.1e30; 7323.59\n"
    )
    r1 = RestricaoEletrica.read(conteudo)

    assert isinstance(r1.alias_eletrico(codigo_alias=1), AliasEletrico)
    av = r1.alias_eletrico_valor(codigo_alias=1)
    assert isinstance(av, AliasEletricoValorPeriodoPatamar)
    assert av.valor == 1756.84

    ex = r1.expressao_eletrica(codigo_expressao=1)
    assert isinstance(ex, ExpressaoEletrica)
    assert ex.formula == "ener_interc(3,1) - ener_interc(1,3)"

    assert isinstance(
        r1.restricao_eletrica_horizonte(codigo_restricao=401),
        RestricaoEletricaHorizontePeriodo,
    )
    assert isinstance(
        r1.restricao_eletrica_formula(codigo_restricao=401),
        RestricaoEletricaFormula,
    )
    assert isinstance(
        r1.restricao_eletrica_inequacao(codigo_restricao=401),
        RestricaoEletricaInequacao,
    )
    assert isinstance(
        r1.restricao_eletrica_violacao(codigo_restricao=401),
        RestricaoEletricaViolacao,
    )
    lim = r1.restricao_eletrica_limites(codigo_restricao=401)
    assert isinstance(lim, RestricaoEletricaLimitesFormulaPeriodoPatamar)
    assert lim.limite_inferior == -1e31
    assert lim.limite_superior == 6300.0

    rf = r1.re_formula(codigo_restricao=1)
    assert isinstance(rf, ReFormula)
    assert rf.formula == "ger_usih(285) + ger_usih(287)"
    assert isinstance(r1.re_horiz_per(codigo_restricao=1), ReHorizPer)
    rl = r1.re_lim_form_per_pat(codigo_restricao=1)
    assert isinstance(rl, ReLimFormPerPat)
    assert rl.limite_inferior == -1.1e30

    buf = io.StringIO()
    r1.write(buf)
    r2 = RestricaoEletrica.read(buf.getvalue())
    assert r1 == r2
