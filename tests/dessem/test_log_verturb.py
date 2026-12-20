from datetime import datetime

from idessem.dessem.log_verturb import LogVerturb


def test_log_verturb_leitura_e_comparacao():
    conteudo = (
        "*  MODELO DESSEM     - VERSAO 22.0.2 - Marco de 2026 (CPLEX) *\n"
        "  TE  PMO - ABRIL/26 - Data do Caso: 14/04/2026\n"
        "------;------;--------------------;---------------;----------;\n"
        " IPER ; USIH ;        NOME        ;   VERT.TURB   ;   UNID   ;\n"
        "------;------;--------------------;---------------;----------;\n"
        "     1;    66; ITAIPU             ;       125.5000;   m3/s   ;\n"
    )
    l1 = LogVerturb.read(conteudo)
    l2 = LogVerturb.read(conteudo)
    assert l1.versao == "22.0.2"
    assert l1.data_estudo == datetime(2026, 4, 14)
    df = l1.tabela
    assert df is not None and len(df) == 1
    assert df.at[0, "codigo_usina"] == 66
    assert df.at[0, "vertimento_turbinavel"] == 125.5
    assert l1 == l2
    l2.tabela.iloc[0, 0] = -1
    assert l1 != l2
