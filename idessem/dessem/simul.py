from typing import Any, Dict, Optional, TypeVar

import pandas as pd  # type: ignore
from cfinterface.files.sectionfile import SectionFile

from idessem.dessem.modelos.simul import BlocoSimul


class Simul(SectionFile):
    """
    Armazena os dados de simulação pré-estudo do DESSEM (`simul.dat`).
    """

    T = TypeVar("T")

    SECTIONS = [BlocoSimul]

    def __bloco(self) -> Optional[BlocoSimul]:
        b = self.data.get_sections_of_type(BlocoSimul)
        if isinstance(b, BlocoSimul):
            return b
        return None

    @property
    def cabecalho(self) -> Optional[Dict[str, Any]]:
        """
        Obtém o cabeçalho temporal do período de simulação.

        :return: Dicionário com data/hora inicial e flag `OPERUH`.
        :rtype: dict[str, Any] | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("cabecalho")
        return None

    @cabecalho.setter
    def cabecalho(self, valor: Dict[str, Any]) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["cabecalho"] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def disc(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de discretização (`DISC`) do `simul.dat`.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("disc")
        return None

    @disc.setter
    def disc(self, valor: pd.DataFrame) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["disc"] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def voli(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de volumes iniciais (`VOLI`) do `simul.dat`.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("voli")
        return None

    @voli.setter
    def voli(self, valor: pd.DataFrame) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["voli"] = valor
        else:
            raise ValueError("Campo não lido")

    @property
    def oper(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de dados operativos (`OPER`) do `simul.dat`.

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            return b.data.get("oper")
        return None

    @oper.setter
    def oper(self, valor: pd.DataFrame) -> None:
        b = self.__bloco()
        if b is not None and isinstance(b.data, dict):
            b.data["oper"] = valor
        else:
            raise ValueError("Campo não lido")
