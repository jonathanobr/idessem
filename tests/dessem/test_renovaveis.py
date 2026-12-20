import io

from idessem.dessem.modelos.renovaveis import (
    ARMAZENAMENTOCAD,
    ARMAZENAMENTOINIC,
    ARMAZENAMENTOLIMITES,
    EOLICA,
    EOLICABARRA,
    EOLICASUBM,
    EOLICAGERACAO,
    SOLAR,
    SOLARBARRA,
    SOLARSUBM,
    SOLARGERACAO,
)
from idessem.dessem.renovaveis import Renovaveis
from tests.mocks.mock_open import mock_open
from unittest.mock import MagicMock, patch

from tests.mocks.arquivos.renovaveis import (
    MockEolica,
    MockEolicaBarra,
    MockEolicaGeracao,
    MockEolicaSubmercado,
    MockRenovaveis,
)

ARQ_TESTE = "./tests/__init__.py"


def test_registro_eolica_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockEolica))
    r = EOLICA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [
        1,
        "A3AREA_AREAL_00260_UHE",
        9999,
        1.0,
        0,
    ]

    assert r.codigo_usina == 1
    r.codigo_usina = -1
    assert r.codigo_usina == -1
    assert r.nome_usina == "A3AREA_AREAL_00260_UHE"
    r.nome_usina = "TESTE"
    assert r.nome_usina == "TESTE"
    assert r.potencia_maxima == 9999
    r.potencia_maxima = 1
    assert r.potencia_maxima == 1
    assert r.fator_capacidade == 1.0
    r.fator_capacidade = 0.5
    assert r.fator_capacidade == 0.5
    assert r.constrained_off == 0
    r.constrained_off = 1
    assert r.constrained_off == 1


def test_registro_eolicabarra_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockEolicaBarra))
    r = EOLICABARRA()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [3, 286]

    assert r.codigo_usina == 3
    r.codigo_usina = 2
    assert r.codigo_usina == 2
    assert r.codigo_barra == 286
    r.codigo_barra = 50
    assert r.codigo_barra == 50


def test_registro_eolicasubmercado_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockEolicaSubmercado))
    r = EOLICASUBM()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [1, "SE"]

    assert r.codigo_usina == 1
    r.codigo_usina = 2
    assert r.codigo_usina == 2
    assert r.submercado == "SE"
    r.submercado = "S"
    assert r.submercado == "S"


def test_registro_eolicageracao_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockEolicaGeracao))
    r = EOLICAGERACAO()
    with patch("builtins.open", m):
        with open("", "") as fp:
            r.read(fp)

    assert r.data == [1, 12, 0, 0, 12, 13, 0, 2]

    assert r.codigo_usina == 1
    r.codigo_usina = 2
    assert r.codigo_usina == 2
    assert r.dia_inicio == 12
    r.dia_inicio = 1
    assert r.dia_inicio == 1
    assert r.hora_inicio == 0
    r.hora_inicio = 1
    assert r.hora_inicio == 1
    assert r.meia_hora_inicio == 0
    r.meia_hora_inicio = 1
    assert r.meia_hora_inicio == 1
    assert r.dia_fim == 12
    r.dia_fim = 1
    assert r.dia_fim == 1
    assert r.hora_fim == 13
    r.hora_fim = 12
    assert r.hora_fim == 12
    assert r.meia_hora_fim == 0
    r.meia_hora_fim = 1
    assert r.meia_hora_fim == 1
    assert r.geracao == 2
    r.geracao = 1
    assert r.geracao == 1


def test_campos_nao_encontrados_renovaveis():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        d = Renovaveis.read("")
    assert d.eolica() is None
    assert d.eolicabarra() is None
    assert d.eolicasubm() is None
    assert d.eolica_geracao() is None
    assert d.solar() is None
    assert d.solarbarra() is None
    assert d.solarsubm() is None
    assert d.solar_geracao() is None
    assert d.armazenamento_cad() is None
    assert d.armazenamento_inic() is None
    assert d.armazenamento_limites() is None


def test_campos_encontrados_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockRenovaveis))
    with patch("builtins.open", m):
        d = Renovaveis.read(ARQ_TESTE)
    assert d.eolica() is not None
    assert d.eolicabarra() is not None
    assert d.eolicasubm() is not None
    assert d.eolica_geracao() is not None


def test_eq_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockRenovaveis))
    with patch("builtins.open", m):
        d1 = Renovaveis.read(ARQ_TESTE)
        d2 = Renovaveis.read(ARQ_TESTE)
        assert d1 == d2


def test_neq_renovaveis():
    m: MagicMock = mock_open(read_data="".join(MockRenovaveis))
    with patch("builtins.open", m):
        d1 = Renovaveis.read(ARQ_TESTE)
        d2 = Renovaveis.read(ARQ_TESTE)
        d2.eolica()[0].codigo_usina = -1
        assert d1 != d2


def test_leitura_escrita_renovaveis():
    m_leitura: MagicMock = mock_open(read_data="".join(MockRenovaveis))
    with patch("builtins.open", m_leitura):
        d1 = Renovaveis.read(ARQ_TESTE)
    m_escrita: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m_escrita):
        d1.write(ARQ_TESTE)
        # Recupera o que foi escrito
        chamadas = m_escrita.mock_calls
        linhas_escritas = [
            chamadas[i].args[0] for i in range(2, len(chamadas) - 1)
        ]
    m_releitura: MagicMock = mock_open(read_data="".join(linhas_escritas))
    with patch("builtins.open", m_releitura):
        d2 = Renovaveis.read(ARQ_TESTE)
        assert d1 == d2


def test_renovaveis_eolica_marcadores_i_f_roundtrip():
    conteudo = "EOLICA-GERACAO ;    1 ;I ;;;F ;;;     12.50 ;\n"
    d1 = Renovaveis.read(conteudo)
    reg = d1.eolica_geracao(codigo_usina=1)
    assert isinstance(reg, EOLICAGERACAO)
    assert reg.dia_inicio == "I"
    assert reg.hora_inicio is None
    assert reg.meia_hora_inicio is None
    assert reg.dia_fim == "F"
    assert reg.hora_fim is None
    assert reg.meia_hora_fim is None
    assert reg.geracao == 12.50

    buf = io.StringIO()
    d1.write(buf)
    d2 = Renovaveis.read(buf.getvalue())
    assert d1 == d2


def test_renovaveis_solar_e_armazenamento_roundtrip():
    conteudo_solar = (
        "SOLAR ;   10 ;UFV TESTE ;    120.50 ;      0.85 ;1;\n"
        "SOLARBARRA ;   10 ;00409 ;\n"
        "SOLARSUBM ;   10 ;NE ;\n"
        "SOLAR-GERACAO ;   10 ;I ;;;F ;;;     55.25 ;\n"
    )
    ds1 = Renovaveis.read(conteudo_solar)
    assert ds1.eolica() is None
    assert ds1.eolicabarra() is None
    assert ds1.eolicasubm() is None
    assert ds1.eolica_geracao() is None

    s = ds1.solar(codigo_usina=10)
    assert isinstance(s, SOLAR)
    assert s.potencia_maxima == 120.50
    assert s.fator_capacidade == 0.85
    assert s.constrained_off == 1

    sb = ds1.solarbarra(codigo_usina=10)
    assert isinstance(sb, SOLARBARRA) and sb.codigo_barra == 409
    ss = ds1.solarsubm(codigo_usina=10)
    assert isinstance(ss, SOLARSUBM) and ss.submercado == "NE"
    sg = ds1.solar_geracao(codigo_usina=10)
    assert isinstance(sg, SOLARGERACAO)
    assert sg.dia_inicio == "I" and sg.dia_fim == "F"
    assert sg.geracao == 55.25

    buf_s = io.StringIO()
    ds1.write(buf_s)
    ds2 = Renovaveis.read(buf_s.getvalue())
    assert ds1 == ds2

    conteudo_bess = (
        "ARMAZENAMENTO-CAD ;    1 ;BESS_TESTE ;    200.00 ;     50.00 ;"
        "     50.00 ;      0.92 ;00286 ;SE ;\n"
        "ARMAZENAMENTO-INIC ;    1 ;     50.00 ;\n"
        "ARMAZENAMENTO-LIMITES ;    1 ; 1 ;I ;;;F ;;;     20.00 ;"
        "    180.00 ;\n"
    )
    db1 = Renovaveis.read(conteudo_bess)
    cad = db1.armazenamento_cad(codigo_bateria=1)
    assert isinstance(cad, ARMAZENAMENTOCAD)
    assert cad.capacidade_armazenamento == 200.00
    assert cad.potencia_carga == 50.00
    assert cad.potencia_descarga == 50.00
    assert cad.eficiencia_descarga == 0.92
    assert cad.codigo_barra == 286
    assert cad.submercado == "SE"

    inic = db1.armazenamento_inic(codigo_bateria=1)
    assert isinstance(inic, ARMAZENAMENTOINIC)
    assert inic.estado_carga_inicial == 50.00

    lim = db1.armazenamento_limites(codigo_bateria=1, tipo_limite=1)
    assert isinstance(lim, ARMAZENAMENTOLIMITES)
    assert lim.dia_inicio == "I" and lim.dia_fim == "F"
    assert lim.limite_inferior == 20.00
    assert lim.limite_superior == 180.00

    buf_b = io.StringIO()
    db1.write(buf_b)
    db2 = Renovaveis.read(buf_b.getvalue())
    assert db1 == db2
