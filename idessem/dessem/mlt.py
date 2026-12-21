import math
from typing import IO, Any, List, Optional, TypeVar, Union

import numpy as np
import pandas as pd  # type: ignore
from cfinterface.files.registerfile import RegisterFile
from cfinterface.storage import StorageType

from idessem.config import MESES_ABREV
from idessem.dessem.modelos.mlt import RegistroPostoMlt

_INT32_MIN = -(2**31)
_INT32_MAX = 2**31 - 1


class Mlt(RegisterFile):
    """
    Armazena as médias de longo termo (MLT) de vazões por posto em formato
    binário (`mlt.dat`, registros de 12 inteiros `int32` little-endian).
    """

    T = TypeVar("T")

    REGISTERS = [RegistroPostoMlt]
    STORAGE = StorageType.BINARY

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)
        self.__df: Optional[pd.DataFrame] = None

    def __monta_df(self) -> Optional[pd.DataFrame]:
        registros: List[RegistroPostoMlt] = [
            r for r in self.data.of_type(RegistroPostoMlt)
        ]
        if not registros:
            return None
        df = pd.DataFrame(
            data=[r.valores for r in registros],
            index=range(1, len(registros) + 1),
            columns=list(MESES_ABREV),
            dtype=int,
        )
        df.index.name = "codigo_posto"
        return df

    @staticmethod
    def __validar_valor_int32(val: Any, codigo_posto: int, mes: str) -> int:
        if isinstance(val, (bool, np.bool_)) or pd.isna(val):
            raise ValueError(
                f"Valor inválido na tabela MLT (posto={codigo_posto}, "
                f"mês={mes}): {val!r}. Esperado inteiro representável em int32."
            )
        if isinstance(val, (int, np.integer)):
            inteiro = int(val)
        elif isinstance(val, (float, np.floating)):
            fval = float(val)
            if not math.isfinite(fval) or not fval.is_integer():
                raise ValueError(
                    f"Valor não inteiro na tabela MLT (posto={codigo_posto}, "
                    f"mês={mes}): {val!r}. Esperado inteiro representável em int32."
                )
            inteiro = int(fval)
        else:
            raise ValueError(
                f"Valor inválido na tabela MLT (posto={codigo_posto}, "
                f"mês={mes}): {val!r}. Esperado inteiro representável em int32."
            )
        if inteiro < _INT32_MIN or inteiro > _INT32_MAX:
            raise ValueError(
                f"Valor fora do intervalo int32 na tabela MLT "
                f"(posto={codigo_posto}, mês={mes}): {inteiro}."
            )
        return inteiro

    def __atualiza_registros(self) -> None:
        if self.__df is None:
            return
        registros: List[RegistroPostoMlt] = [
            r for r in self.data if isinstance(r, RegistroPostoMlt)
        ]
        colunas_ausentes = [
            m for m in MESES_ABREV if m not in self.__df.columns
        ]
        if colunas_ausentes:
            raise ValueError(
                f"Colunas mensais ausentes na tabela MLT: {colunas_ausentes}."
            )
        codigos: List[int] = []
        for idx in self.__df.index:
            if (
                isinstance(idx, (bool, np.bool_))
                or pd.isna(idx)
                or not isinstance(idx, (int, np.integer))
            ):
                raise ValueError(
                    f"Índice `codigo_posto` inválido na tabela MLT: {idx!r}. "
                    f"Esperados inteiros de 1 a {len(registros)}."
                )
            codigos.append(int(idx))
        if len(codigos) != len(set(codigos)):
            raise ValueError(
                "O índice `codigo_posto` da tabela MLT contém códigos duplicados."
            )
        esperados = set(range(1, len(registros) + 1))
        encontrados = set(codigos)
        if encontrados != esperados:
            ausentes = sorted(esperados - encontrados)
            excedentes = sorted(encontrados - esperados)
            raise ValueError(
                "Conjunto de `codigo_posto` incompatível com os registros "
                f"do arquivo MLT (ausentes={ausentes}, excedentes={excedentes})."
            )
        if bool(self.__df[list(MESES_ABREV)].isna().any().any()):
            raise ValueError(
                "A tabela MLT não pode conter valores nulos nas colunas mensais."
            )
        mapa_posicoes = {codigo: pos for pos, codigo in enumerate(codigos)}
        valores_validados: List[List[int]] = []
        for codigo in range(1, len(registros) + 1):
            linha = self.__df.iloc[mapa_posicoes[codigo]]
            valores_validados.append(
                [
                    self.__validar_valor_int32(linha[m], codigo, m)
                    for m in MESES_ABREV
                ]
            )
        for r, vals in zip(registros, valores_validados):
            r.valores = vals

    def write(self, to: Union[str, IO[Any]], *args: Any, **kwargs: Any) -> None:
        self.__atualiza_registros()
        super().write(to, *args, **kwargs)

    @property
    def mlt(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de MLT indexada por `codigo_posto` e colunas mensais.

        Na escrita, os registros são associados explicitamente por
        `codigo_posto` (reordenando quando necessário). Apenas números
        inteiros representáveis em `int32` (incluindo floats exatos como
        `12.0`) são aceitos. A validação é atômica: índices duplicados,
        ausentes, excedentes, inválidos, valores fracionários, não finitos,
        nulos ou fora do intervalo `int32` levantam `ValueError` antes de
        alterar qualquer registro.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        if self.__df is None:
            self.__df = self.__monta_df()
        return self.__df

    @mlt.setter
    def mlt(self, df: pd.DataFrame) -> None:
        self.__df = df
