from datetime import datetime

from idessem.dessem.pdo_eco_fcfcortes_ajustes import PdoEcoFcfCortesAjustes


def test_pdo_eco_fcfcortes_ajustes_leitura():
    conteudo = (
        "*  MODELO DESSEM     - VERSAO 22.0.2 - Marco de 2026 (CPLEX) *\n"
        "  TE  PMO - ABRIL/26 - Data do Caso: 14/04/2026\n"
        "------;--------;------;---------------;-------;-----;-----;------------------------------;----------------;\n"
        " ICUT ;TP.ENTID;ID.ENT;   NomeEntid   ;TP.COEF;ILAG ;IPAT ;           Val.Coef           ;      Unid      ;\n"
        "------;--------;------;---------------;-------;-----;-----;------------------------------;----------------;\n"
        " 0001 ; RHS    ;     0;      -        ;  RHS  ;   0 ;   0 ;        1213139512.87731004   ;  1000$         ;\n"
    )
    p1 = PdoEcoFcfCortesAjustes.read(conteudo, version="20.1")
    p2 = PdoEcoFcfCortesAjustes.read(conteudo, version="20.1")
    assert p1.versao == "22.0.2"
    assert p1.data_estudo == datetime(2026, 4, 14)
    df = p1.tabela
    assert df is not None and len(df) == 1
    assert df.at[0, "indice_corte"] == 1
    assert df.at[0, "tipo_coeficiente"] == "RHS"
    assert df.at[0, "valor_coeficiente"] == 1213139512.87731004
    assert p1 == p2
