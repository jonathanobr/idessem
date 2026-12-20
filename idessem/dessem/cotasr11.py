from typing import Optional, TypeVar

import pandas as pd  # type: ignore
from cfinterface.files.sectionfile import SectionFile

from idessem.dessem.modelos.cotasr11 import BlocoCotasR11


class CotasR11(SectionFile):
    """
    Armazena as cotas anteriores da Régua 11 de Itaipu (`cotasr11.dat`).
    """

    T = TypeVar("T")

    SECTIONS = [BlocoCotasR11]

    @property
    def cotas(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com o histórico de cotas na Régua 11.

        - dia (`int`)
        - hora (`int`)
        - meia_hora (`int`)
        - cota (`float`)

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.data.get_sections_of_type(BlocoCotasR11)
        if isinstance(b, BlocoCotasR11):
            return b.data
        return None

    @cotas.setter
    def cotas(self, valor: pd.DataFrame) -> None:
        b = self.data.get_sections_of_type(BlocoCotasR11)
        if isinstance(b, BlocoCotasR11):
            b.data = valor
        else:
            raise ValueError("Campo não lido")
