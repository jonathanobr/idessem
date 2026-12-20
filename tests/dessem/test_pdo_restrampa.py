from datetime import datetime

from idessem.dessem.pdo_restrampa import PdoRestrampa


def test_pdo_restrampa_leitura_e_comparacao():
    conteudo = (
        "*  MODELO DESSEM     - VERSAO 22.0.2 - Marco de 2026 (CPLEX) *\n"
        "  TE  PMO - ABRIL/26 - Data do Caso: 14/04/2026\n"
        "--;-----;-------;------;--------------;-----------------;------;------------;------------;------------;------------;------------;------------;\n"
        "V ;IPER ;  NUM  ; IUSI ;     NOME     ;     RAMPA       ; UNID ;   ATUAL    ;  ANTERIOR  ;VARIACAO    ;  INFERIOR  ;  SUPERIOR  ; R$/UNIDADE ;\n"
        "--;-----;-------;------;--------------;-----------------;------;------------;------------;------------;------------;------------;------------;\n"
        "   ;   1 ;  3111 ;  18  ; A. VERMELHA  ;      Qtur       ; m3/s ;    2581.40 ;    2425.85 ;     155.55 ;     -      ;     300.00 ;       0.00 ;\n"
    )
    p1 = PdoRestrampa.read(conteudo)
    p2 = PdoRestrampa.read(conteudo)
    assert p1.versao == "22.0.2"
    assert p1.data_estudo == datetime(2026, 4, 14)
    df = p1.tabela
    assert df is not None and len(df) == 1
    assert df.at[0, "codigo_restricao"] == 3111
    assert df.at[0, "codigo_usina"] == 18
    assert df.at[0, "rampa_superior"] == 300.00
    assert p1 == p2
    p2.tabela.iloc[0, 1] = -1
    assert p1 != p2
