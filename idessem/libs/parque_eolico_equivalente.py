from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.libs.modelos.parque_eolico_equivalente import (
    PeeCad,
    PeeConfigPer,
    PeeGerPerPat,
    PeePotInstPer,
    PeeSubm,
)


class ParqueEolicoEquivalente(RegisterFile):
    """
    Armazena dados de parques eólicos equivalentes (`PEE-*`) do arquivo
    `renovaveis.csv` no dialeto LIBS.
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [
        PeePotInstPer,
        PeeGerPerPat,
        PeeConfigPer,
        PeeSubm,
        PeeCad,
    ]

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def pee_cad(
        self,
        codigo_pee: Optional[int] = None,
        nome: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[PeeCad, List[PeeCad], pd.DataFrame]]:
        """
        Obtém registros `PEE-CAD`.

        :param codigo_pee: código do PEE
        :type codigo_pee: int | None
        :param nome: nome do PEE
        :type nome: str | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PeeCad` | list[:class:`PeeCad`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PeeCad, codigo_pee=codigo_pee, nome=nome, df=df
        )

    def pee_config_per(
        self,
        codigo_pee: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[PeeConfigPer, List[PeeConfigPer], pd.DataFrame]]:
        """
        Obtém registros `PEE-CONFIG-PER`.

        :param codigo_pee: código do PEE
        :type codigo_pee: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PeeConfigPer` | list[:class:`PeeConfigPer`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PeeConfigPer, codigo_pee=codigo_pee, df=df
        )

    def pee_subm(
        self,
        codigo_pee: Optional[int] = None,
        codigo_submercado: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[PeeSubm, List[PeeSubm], pd.DataFrame]]:
        """
        Obtém registros `PEE-SUBM`.

        :param codigo_pee: código do PEE
        :type codigo_pee: int | None
        :param codigo_submercado: código do submercado
        :type codigo_submercado: str | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PeeSubm` | list[:class:`PeeSubm`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PeeSubm,
            codigo_pee=codigo_pee,
            codigo_submercado=codigo_submercado,
            df=df,
        )

    def pee_pot_inst_per(
        self,
        codigo_pee: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[PeePotInstPer, List[PeePotInstPer], pd.DataFrame]]:
        """
        Obtém registros `PEE-POT-INST-PER`.

        :param codigo_pee: código do PEE
        :type codigo_pee: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PeePotInstPer` | list[:class:`PeePotInstPer`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PeePotInstPer, codigo_pee=codigo_pee, df=df
        )

    def pee_ger_per_pat(
        self,
        codigo_pee: Optional[int] = None,
        patamar: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[PeeGerPerPat, List[PeeGerPerPat], pd.DataFrame]]:
        """
        Obtém registros `PEE-GER-PER-PAT`.

        :param codigo_pee: código do PEE
        :type codigo_pee: int | None
        :param patamar: índice do patamar
        :type patamar: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PeeGerPerPat` | list[:class:`PeeGerPerPat`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PeeGerPerPat, codigo_pee=codigo_pee, patamar=patamar, df=df
        )
