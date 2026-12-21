from datetime import datetime
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from idessem.dessem.pdo_sist import PdoSist
from tests.mocks.arquivos.pdo_sist import MockPdoSist
from tests.mocks.mock_open import mock_open

ARQ_TESTE = "./tests/__init__.py"


def test_atributos_encontrados_pdo_sist():
    m: MagicMock = mock_open(read_data="".join(MockPdoSist))
    with patch("builtins.open", m):
        log = PdoSist.read(ARQ_TESTE)
        assert log.versao is not None
        assert log.data_estudo is not None
        assert log.tabela is not None


def test_versao_pdo_sist():
    m: MagicMock = mock_open(read_data="".join(MockPdoSist))
    with patch("builtins.open", m):
        log = PdoSist.read(ARQ_TESTE)
        assert log.versao == "19.3"


def test_data_estudo_pdo_sist():
    m: MagicMock = mock_open(read_data="".join(MockPdoSist))
    with patch("builtins.open", m):
        log = PdoSist.read(ARQ_TESTE)
        assert log.data_estudo == datetime(year=2022, month=8, day=11)


def test_tabela_pdo_sist():
    m: MagicMock = mock_open(read_data="".join(MockPdoSist))
    with patch("builtins.open", m):
        log = PdoSist.read(ARQ_TESTE)
        assert log.tabela.at[0, "estagio"] == 1
        assert log.tabela.at[0, "nome_patamar"] == "LEVE"
        assert log.tabela.at[0, "nome_submercado"] == "SE"
        assert log.tabela.at[0, "cmo"] == 71.48
        assert log.tabela.at[0, "demanda"] == 36935.91
        assert log.tabela.at[0, "perdas"] == "-"
        assert log.tabela.at[0, "geracao_pequenas_usinas"] == 0.0
        assert log.tabela.at[0, "geracao_fixa_barra"] == 0.0
        assert log.tabela.at[0, "geracao_renovavel"] == 5006.00
        assert log.tabela.at[0, "geracao_hidraulica"] == 27152.97
        assert log.tabela.at[0, "geracao_termica"] == 2555.95
        assert log.tabela.at[0, "consumo_elevatorias"] == 108.62
        assert log.tabela.at[0, "importacao"] == 6479.64
        assert log.tabela.at[0, "exportacao"] == 6079.64
        assert log.tabela.at[0, "corte_carga"] == 0.0
        assert log.tabela.at[0, "saldo"] == -3461.61
        assert log.tabela.at[0, "recebimento"] == 3461.61
        assert log.tabela.at[0, "geracao_termica_minima"] == 2555.95
        assert log.tabela.at[0, "geracao_termica_maxima"] == 9489.79
        assert log.tabela.at[0, "energia_armazenada"] == 122020.78


def test_eq_pdo_sist():
    m: MagicMock = mock_open(read_data="".join(MockPdoSist))
    with patch("builtins.open", m):
        log1 = PdoSist.read(ARQ_TESTE)
        log2 = PdoSist.read(ARQ_TESTE)
        assert log1 == log2


def test_neq_pdo_sist():
    m: MagicMock = mock_open(read_data="".join(MockPdoSist))
    with patch("builtins.open", m):
        log1 = PdoSist.read(ARQ_TESTE)
        log2 = PdoSist.read(ARQ_TESTE)
        log1.tabela.iloc[0, 0] = -1
        assert log1 != log2


def test_pdo_sist_versao_12_sem_grenova():
    conteudo = (
        "*  MODELO DESSEM     - VERSAO 12.8 - Junho de 2018 (CPLEX) *\n"
        "  TE  PMO - JULHO/18 - Data do Caso: 15/07/2018\n"
        "------;--------;------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;\n"
        " IPER ;  Pat   ; Sist ;   $/MWH    ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;    MWH     ;\n"
        "------;--------;------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;\n"
        "     1; LEVE   ; SE   ;      215.50;    35000.00;     -      ;       10.00;        0.00;    25000.00;     3000.00;       50.00;     4000.00;     2000.00;        0.00;    -1000.00;     1000.00;     2500.00;     8000.00;   110000.00;\n"
    )
    # Detecção automática pelo cabeçalho (sem version explícito)
    for opcoes in [{}, {"version": "12"}]:
        log = PdoSist.read(conteudo, **opcoes)
        df = log.tabela
        assert df is not None
        assert df.at[0, "geracao_renovavel"] is None
        assert df.at[0, "geracao_hidraulica"] == 25000.00
        assert df.at[0, "geracao_termica"] == 3000.00
        assert df.at[0, "energia_armazenada"] == 110000.00

    # Versão explícita incompatível com arquivo v12
    with pytest.raises(ValueError, match='"12"'):
        PdoSist.read(conteudo, version="19")


def test_pdo_sist_versao_19_e_incompativel():
    conteudo_v19 = "".join(MockPdoSist)
    for opcoes in [{}, {"version": "19"}]:
        log = PdoSist.read(conteudo_v19, **opcoes)
        df = log.tabela
        assert df is not None
        assert df.at[0, "geracao_renovavel"] == 5006.00
        assert df.at[0, "geracao_hidraulica"] == 27152.97
        assert df.at[0, "energia_armazenada"] == 122020.78

    with pytest.raises(ValueError, match='"19"'):
        PdoSist.read(conteudo_v19, version="12")


def test_pdo_sist_validacao_campos_por_linha():
    cabecalho = (
        "*  MODELO DESSEM     - VERSAO 12.8 - Junho de 2018 (CPLEX) *\n"
        "  TE  PMO - JULHO/18 - Data do Caso: 15/07/2018\n"
        "------;--------;------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;\n"
        " IPER ;  Pat   ; Sist ;   $/MWH    ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;     MW     ;    MWH     ;\n"
        "------;--------;------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;------------;\n"
    )
    linha_ok = "     1; LEVE   ; SE   ;      215.50;    35000.00;     -      ;       10.00;        0.00;    25000.00;     3000.00;       50.00;     4000.00;     2000.00;        0.00;    -1000.00;     1000.00;     2500.00;     8000.00;   110000.00;\n"

    # Campos vazios internos (espaços e ';;') e campo final vazio
    campos_espaco = linha_ok.rstrip("\n").split(";")
    campos_espaco[7] = "            "
    linha_espaco = ";".join(campos_espaco) + "\n"

    campos_vazio = linha_ok.rstrip("\n").split(";")
    campos_vazio[7] = ""
    campos_vazio[18] = ""
    linha_vazio = ";".join(campos_vazio) + "\n"

    log = PdoSist.read(cabecalho + linha_espaco + linha_vazio)
    df = log.tabela
    assert df is not None
    assert len(df) == 2
    assert pd.isna(df.at[0, "geracao_fixa_barra"])
    assert df.at[0, "geracao_hidraulica"] == 25000.00
    assert df.at[0, "energia_armazenada"] == 110000.00
    assert pd.isna(df.at[1, "geracao_fixa_barra"])
    assert df.at[1, "geracao_hidraulica"] == 25000.00
    assert pd.isna(df.at[1, "energia_armazenada"])

    # Linha curta (campo removido com delimitador) na linha 6
    campos_curta = linha_ok.rstrip("\n").split(";")
    del campos_curta[8]
    linha_curta = ";".join(campos_curta) + "\n"
    with pytest.raises(ValueError, match=r"Linha 6.*18.*19"):
        PdoSist.read(cabecalho + linha_curta)

    # Linha curta na 2a linha de dados (linha 7)
    with pytest.raises(ValueError, match=r"Linha 7.*18.*19"):
        PdoSist.read(cabecalho + linha_ok + linha_curta)

    # Coluna excedente (20 campos em cabeçalho v12 de 19)
    linha_excedente = linha_ok.rstrip("\n") + "        0.00;\n"
    with pytest.raises(ValueError, match=r"Linha 6.*20.*19"):
        PdoSist.read(cabecalho + linha_excedente)
