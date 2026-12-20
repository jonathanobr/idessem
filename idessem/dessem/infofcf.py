from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.dessem.modelos.infofcf import (
    BENFUT,
    FCFFIX,
    MAPFCFCGTMIN,
    MAPFCFDURPAT,
    MAPFCFSISGNL,
    MAPFCFTVIAG,
)


class Infofcf(RegisterFile):
    """
    Armazena informações auxiliares sobre os cortes da FCF do DESSEM
    (`infofcf.dat`).
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [
        MAPFCFTVIAG,
        MAPFCFSISGNL,
        MAPFCFDURPAT,
        MAPFCFCGTMIN,
        FCFFIX,
        BENFUT,
    ]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def mapfcf_tviag(
        self,
        codigo_usina: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[MAPFCFTVIAG, List[MAPFCFTVIAG], pd.DataFrame]]:
        """
        Obtém um ou mais registros `MAPFCF TVIAG`.

        :param codigo_usina: código da usina hidrelétrica
        :type codigo_usina: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`MAPFCFTVIAG` | list[:class:`MAPFCFTVIAG`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            MAPFCFTVIAG,
            codigo_usina=codigo_usina,
            df=df,
        )

    def mapfcf_sisgnl(
        self,
        codigo_submercado: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[MAPFCFSISGNL, List[MAPFCFSISGNL], pd.DataFrame]]:
        """
        Obtém um ou mais registros `MAPFCF SISGNL`.

        :param codigo_submercado: código do submercado
        :type codigo_submercado: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`MAPFCFSISGNL` | list[:class:`MAPFCFSISGNL`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            MAPFCFSISGNL,
            codigo_submercado=codigo_submercado,
            df=df,
        )

    def mapfcf_durpat(
        self,
        lag: Optional[int] = None,
        patamar: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[MAPFCFDURPAT, List[MAPFCFDURPAT], pd.DataFrame]]:
        """
        Obtém um ou mais registros `MAPFCF DURPAT`.

        :param lag: índice do lag
        :type lag: int | None
        :param patamar: índice do patamar
        :type patamar: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`MAPFCFDURPAT` | list[:class:`MAPFCFDURPAT`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            MAPFCFDURPAT,
            lag=lag,
            patamar=patamar,
            df=df,
        )

    def mapfcf_cgtmin(
        self,
        df: bool = False,
    ) -> Optional[Union[MAPFCFCGTMIN, List[MAPFCFCGTMIN], pd.DataFrame]]:
        """
        Obtém um ou mais registros `MAPFCF CGTMIN`.

        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`MAPFCFCGTMIN` | list[:class:`MAPFCFCGTMIN`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(MAPFCFCGTMIN, df=df)

    def fcffix(
        self,
        tipo_entidade: Optional[str] = None,
        codigo_entidade: Optional[int] = None,
        variavel: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[FCFFIX, List[FCFFIX], pd.DataFrame]]:
        """
        Obtém um ou mais registros `FCFFIX`.

        :param tipo_entidade: tipo da entidade
        :type tipo_entidade: str | None
        :param codigo_entidade: código da entidade
        :type codigo_entidade: int | None
        :param variavel: nome da variável
        :type variavel: str | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`FCFFIX` | list[:class:`FCFFIX`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            FCFFIX,
            tipo_entidade=tipo_entidade,
            codigo_entidade=codigo_entidade,
            variavel=variavel,
            df=df,
        )

    def benfut(
        self,
        codigo_submercado: Optional[int] = None,
        estagio: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[BENFUT, List[BENFUT], pd.DataFrame]]:
        """
        Obtém um ou mais registros `BENFUT`.

        :param codigo_submercado: código do submercado
        :type codigo_submercado: int | None
        :param estagio: índice do estágio
        :type estagio: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`BENFUT` | list[:class:`BENFUT`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            BENFUT,
            codigo_submercado=codigo_submercado,
            estagio=estagio,
            df=df,
        )
