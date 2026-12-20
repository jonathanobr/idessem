from typing import Optional, TypeVar

import pandas as pd  # type: ignore
from cfinterface.files.sectionfile import SectionFile

from idessem.libs.modelos.indice import SecaoIndiceLibs


class IndiceLibs(SectionFile):
    """
    Armazena o índice de arquivos CSV da funcionalidade LIBS
    (`indice.csv` / `indices.csv`).
    """

    T = TypeVar("T")

    SECTIONS = [SecaoIndiceLibs]

    @property
    def indices(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de mapeamento de mnemônicos LIBS para arquivos CSV.

        - mnemonico (`str`)
        - descricao (`str`)
        - arquivo (`str`)

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.data.get_sections_of_type(SecaoIndiceLibs)
        if isinstance(b, SecaoIndiceLibs):
            return b.data
        return None

    @indices.setter
    def indices(self, valor: pd.DataFrame) -> None:
        b = self.data.get_sections_of_type(SecaoIndiceLibs)
        if isinstance(b, SecaoIndiceLibs):
            b.data = valor
        else:
            raise ValueError("Campo não lido")
