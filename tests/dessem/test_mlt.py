import io
import struct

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
