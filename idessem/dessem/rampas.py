from typing import Optional, TypeVar

import pandas as pd  # type: ignore
from cfinterface.files.sectionfile import SectionFile

from idessem.dessem.modelos.rampas import BlocoTrajetorias


class Rampas(SectionFile):
    """
    Armazena as trajetórias de acionamento e desligamento de unidades
    geradoras termelétricas do DESSEM (`rampas.dat`).
    """

    T = TypeVar("T")

    SECTIONS = [BlocoTrajetorias]

    @property
    def trajetorias(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela de trajetórias térmicas.

        - codigo_usina (`int`)
        - codigo_unidade (`int`)
        - codigo_configuracao (`int`)
        - tipo_ciclo (`str`)
        - tipo_trajetoria (`str`)
        - potencia (`float`)
        - tempo (`int`)
        - flag_meia_hora (`int`)

        :return: A tabela como um DataFrame.
        :rtype: pd.DataFrame | None
        """
        b = self.data.get_sections_of_type(BlocoTrajetorias)
        if isinstance(b, BlocoTrajetorias):
            return b.data
        return None

    @trajetorias.setter
    def trajetorias(self, valor: pd.DataFrame) -> None:
        b = self.data.get_sections_of_type(BlocoTrajetorias)
        if isinstance(b, BlocoTrajetorias):
            b.data = valor
        else:
            raise ValueError("Campo não lido")
