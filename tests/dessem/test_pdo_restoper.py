from datetime import datetime

from idessem.dessem.pdo_restoper import PdoRestoper


def test_pdo_restoper_leitura_e_comparacao():
    conteudo = (
        "*  MODELO DESSEM     - VERSAO 22.0.2 - Marco de 2026 (CPLEX) *\n"
        "  TE  PMO - ABRIL/26 - Data do Caso: 14/04/2026\n"
        "-------;---------;-----;-------;-------;--------------;------;------;------;-------;---------;------;--------------;------------;------------;------------;----------------;----------------------------------------------------;-------------;\n"
        " Trata ;   Stat  ;IPER ;  Pat  ; IUSI  ;     Nome     ; Sist ; Tipo ; Cod  ;  Num  ;  Fator  ;Aplic ;Valor elemento;    Linf    ;Valor Restr.;    Lsup    ;   Multipl      ;                       obs                          ;justificativa;\n"
        "-------;---------;-----;-------;-------;--------------;------;------;------;-------;---------;------;--------------;------------;------------;------------;----------------;----------------------------------------------------;-------------;\n"
        " OTIMI ;CONJUNTA ;  1  ; MEDIA ;    66 ; ITAIPU       ; SE   ; H-RV ;   RE ;   914 ;  1.0000 ;  -   ;    3645.0000 ;     313.00 ;   313.0000 ;    3132.00 ;       -0.00480 ;   0-  0-  0-  0-  0-  0-  0-  0-  0-  0-  0-  0-   ;RE-ENTDADOS  ;\n"
    )
    p1 = PdoRestoper.read(conteudo)
    p2 = PdoRestoper.read(conteudo)
    assert p1.versao == "22.0.2"
    assert p1.data_estudo == datetime(2026, 4, 14)
    df = p1.tabela
    assert df is not None and len(df) == 1
    assert df.at[0, "estagio"] == 1
    assert df.at[0, "codigo_restricao"] == 914
    assert df.at[0, "multiplicador"] == -0.00480
    assert df.at[0, "justificativa"] == "RE-ENTDADOS"
    assert p1 == p2
    p2.tabela.iloc[0, 2] = -1
    assert p1 != p2
