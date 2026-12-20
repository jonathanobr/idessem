from typing import Optional, TypeVar

import pandas as pd  # type: ignore
from cfinterface.files.sectionfile import SectionFile

from idessem.dessem.modelos.ilstri import BlocoTabelaIlstri


class Ilstri(SectionFile):
    """
    Armazena a tabela de vazões do Canal Pereira Barreto (`ils_tri.dat`).
    """

    T = TypeVar("T")

    SECTIONS = [BlocoTabelaIlstri]

    def __bloco(self) -> Optional[BlocoTabelaIlstri]:
        b = self.data.get_sections_of_type(BlocoTabelaIlstri)
        if isinstance(b, BlocoTabelaIlstri):
            return b
        return None

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a matriz de vazões indexada por `desnivel_cm` e colunas de nível.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("tabela")
        return None

    @tabela.setter
    def tabela(self, valor: pd.DataFrame) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["tabela"] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def vazao_normal(self) -> Optional[pd.DataFrame]:
        """
        Obtém a linha resumo de vazão normal (`NOR`).

        :return: DataFrame com colunas `nivel` e `vazao`.
        :rtype: pd.DataFrame | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("vazao_normal")
        return None

    @vazao_normal.setter
    def vazao_normal(self, valor: pd.DataFrame) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["vazao_normal"] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def vazao_maxima(self) -> Optional[pd.DataFrame]:
        """
        Obtém a linha resumo de vazão máxima (`MAX`).

        :return: DataFrame com colunas `nivel` e `vazao`.
        :rtype: pd.DataFrame | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("vazao_maxima")
        return None

    @vazao_maxima.setter
    def vazao_maxima(self, valor: pd.DataFrame) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["vazao_maxima"] = valor
        else:
            raise ValueError("Campo não lido")
