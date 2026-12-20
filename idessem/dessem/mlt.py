from typing import IO, Any, List, Optional, TypeVar, Union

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
        for (_, linha), r in zip(self.__df.iterrows(), registros):
            r.valores = [int(linha[m]) for m in MESES_ABREV]

    def write(self, to: Union[str, IO[Any]], *args: Any, **kwargs: Any) -> None:
        self.__atualiza_registros()
        super().write(to, *args, **kwargs)

    @property
    def mlt(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de MLT indexada por `codigo_posto` e colunas mensais.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        if self.__df is None:
            self.__df = self.__monta_df()
        return self.__df

    @mlt.setter
    def mlt(self, df: pd.DataFrame) -> None:
        self.__df = df
