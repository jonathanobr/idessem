import io
import struct

import pandas as pd
import pytest

from idessem.dessem.mlt import Mlt
from idessem.dessem.modelos.mlt import RegistroPostoMlt


def test_mlt_binary_roundtrip_e_mutacao():
    posto1 = tuple(range(100, 112))
    posto2 = tuple(range(200, 212))
    raw = struct.pack("<12i12i", *(posto1 + posto2))

    m1 = Mlt.read(raw)
    df = m1.mlt
    assert df is not None
    assert df.shape == (2, 12)
    assert df.loc[1, "JAN"] == 100
    assert df.loc[2, "DEZ"] == 211

    df.loc[1, "JAN"] = 999
    buf = io.BytesIO()
    m1.write(buf)

    m2 = Mlt.read(buf.getvalue())
    assert m2.mlt is not None
    assert m2.mlt.loc[1, "JAN"] == 999
    assert m2.mlt.loc[2, "DEZ"] == 211
    assert m1 == m2


def test_mlt_indice_invertido_preserva_associacao_postos():
    raw = struct.pack("<24i", *range(24))
    m1 = Mlt.read(raw)
    assert m1.mlt is not None
    m1.mlt = m1.mlt.sort_index(ascending=False)

    buf = io.BytesIO()
    m1.write(buf)
    m2 = Mlt.read(buf.getvalue())
    assert m2.mlt is not None
    assert m2.mlt.JAN.to_dict() == {1: 0, 2: 12}
    assert m2.mlt.DEZ.to_dict() == {1: 11, 2: 23}


def test_mlt_rejeita_indice_duplicado_ausente_e_excedente():
    raw = struct.pack("<24i", *range(24))
    m = Mlt.read(raw)
    assert m.mlt is not None
    orig = m.mlt.copy()

    # Índice duplicado
    m.mlt = pd.concat([orig.iloc[[0]], orig.iloc[[0]]])
    with pytest.raises(ValueError, match="duplicados"):
        m.write(io.BytesIO())

    # Posto ausente
    m.mlt = orig.drop(index=2)
    with pytest.raises(ValueError, match="ausentes=\\[2\\]"):
        m.write(io.BytesIO())

    # Posto excedente (quantidade maior)
    extra = orig.iloc[[0]].copy()
    extra.index = [3]
    m.mlt = pd.concat([orig, extra])
    with pytest.raises(ValueError, match="excedentes=\\[3\\]"):
        m.write(io.BytesIO())

    # Posto substituído (ausente + excedente)
    m.mlt = orig.rename(index={2: 3})
    with pytest.raises(ValueError, match="ausentes=\\[2\\], excedentes=\\[3\\]"):
        m.write(io.BytesIO())

    # Nenhum registro original foi corrompido
    m.mlt = orig
    buf = io.BytesIO()
    m.write(buf)
    assert buf.getvalue() == raw


def test_mlt_validacao_int32_fracao_infinito_e_atomicidade():
    raw = struct.pack("<24i", *range(24))

    # Float exato (12.0) deve ser aceito
    m_ok = Mlt.read(raw)
    assert m_ok.mlt is not None
    df_ok = m_ok.mlt.astype(float)
    df_ok.at[1, "JAN"] = 12.0
    m_ok.mlt = df_ok
    buf_ok = io.BytesIO()
    m_ok.write(buf_ok)
    m_ok_lido = Mlt.read(buf_ok.getvalue())
    assert m_ok_lido.mlt is not None
    assert m_ok_lido.mlt.at[1, "JAN"] == 12

    # Fração, infinitos, overflow e underflow int32 devem levantar ValueError
    for valor_invalido in (
        12.75,
        float("inf"),
        float("-inf"),
        2**31,
        -(2**31) - 1,
    ):
        m_err = Mlt.read(raw)
        assert m_err.mlt is not None
        df_err = m_err.mlt.astype(float)
        df_err.at[1, "JAN"] = valor_invalido
        m_err.mlt = df_err
        buf_err = io.BytesIO()
        with pytest.raises(ValueError):
            m_err.write(buf_err)
        assert not buf_err.getvalue()

    # Booleanos e tipos não numéricos devem levantar ValueError
    for valor_invalido_obj in (True, "12"):
        m_obj = Mlt.read(raw)
        assert m_obj.mlt is not None
        df_obj = m_obj.mlt.astype(object)
        df_obj.at[1, "JAN"] = valor_invalido_obj
        m_obj.mlt = df_obj
        buf_obj = io.BytesIO()
        with pytest.raises(ValueError):
            m_obj.write(buf_obj)
        assert not buf_obj.getvalue()

    # Atomicidade: erro no último posto não altera registros anteriores
    m_atom = Mlt.read(raw)
    assert m_atom.mlt is not None
    df_atom = m_atom.mlt.astype(float)
    df_atom.at[1, "JAN"] = 999.0
    df_atom.at[2, "DEZ"] = 12.75
    m_atom.mlt = df_atom
    buf_atom = io.BytesIO()
    with pytest.raises(ValueError):
        m_atom.write(buf_atom)
    assert not buf_atom.getvalue()
    regs = list(m_atom.data.of_type(RegistroPostoMlt))
    assert regs[0].valores[0] == 0
    assert regs[1].valores[11] == 23
