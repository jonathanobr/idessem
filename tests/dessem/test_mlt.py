import io
import struct

import pandas as pd
import pytest

from idessem.dessem.mlt import Mlt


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
