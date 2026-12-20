from datetime import datetime

from idessem.dessem.pdo_oper_rsttab import PdoOperRsttab


def test_pdo_oper_rsttab_leitura_e_comparacao():
    conteudo = (
        "*  MODELO DESSEM     - VERSAO 22.0.2 - Marco de 2026 (CPLEX) *\n"
        "  TE  PMO - ABRIL/26 - Data do Caso: 14/04/2026\n"
        "-----;-------;----------------------------------------------------;-------;---------;------------;-------------;-------------;---------;-------;------------;--------------------;\n"
        "IPER ;NumRest;                        Nome                        ;NumDREF; Num RE. ;  SomFlux   ; Limite tab. ; Limite uti. ;Tip.Param;Num.Par; Val.Param  ;      Multip.       ;\n"
        "-----;-------;----------------------------------------------------;-------;---------;------------;-------------;-------------;---------;-------;------------;--------------------;\n"
        "   1 ;   197 ; Fornecimento Sudeste (FSUL)                        ;     0 ;    986  ;   -9784.12 ;    7000.00  ;    7000.00  ;   CARGA ; S     ;    13495.6 ;         0.00000000 ;\n"
    )
    p1 = PdoOperRsttab.read(conteudo)
    p2 = PdoOperRsttab.read(conteudo)
    assert p1.versao == "22.0.2"
    assert p1.data_estudo == datetime(2026, 4, 14)
    df = p1.tabela
    assert df is not None and len(df) == 1
    assert df.at[0, "codigo_restricao"] == 197
    assert df.at[0, "codigo_re"] == 986
    assert df.at[0, "somatorio_fluxo"] == -9784.12
    assert p1 == p2
    p2.tabela.iloc[0, 0] = -1
    assert p1 != p2
