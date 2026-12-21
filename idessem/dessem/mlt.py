from typing import IO, Any, List, Optional, TypeVar, Union

import numpy as np
import pandas as pd  # type: ignore
from cfinterface.files.registerfile import RegisterFile
from cfinterface.storage import StorageType

from idessem.config import MESES_ABREV
from idessem.dessem.modelos.mlt import RegistroPostoMlt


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
                isinstance(idx, bool)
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
        for codigo, r in enumerate(registros, start=1):
            linha = self.__df.iloc[mapa_posicoes[codigo]]
            r.valores = [int(linha[m]) for m in MESES_ABREV]

    def write(self, to: Union[str, IO[Any]], *args: Any, **kwargs: Any) -> None:
        self.__atualiza_registros()
        super().write(to, *args, **kwargs)

    @property
    def mlt(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de MLT indexada por `codigo_posto` e colunas mensais.

        Na escrita, os registros são associados explicitamente por
        `codigo_posto` (reordenando quando necessário). Índices duplicados,
        ausentes, excedentes, inválidos ou com valores mensais nulos
        levantam `ValueError` sem alterar os registros originais.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        if self.__df is None:
            self.__df = self.__monta_df()
        return self.__df

    @mlt.setter
    def mlt(self, df: pd.DataFrame) -> None:
        self.__df = df
