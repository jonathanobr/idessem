from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.dessem.modelos.restseg import (
    TABSEGCELULA,
    TABSEGINDICE,
    TABSEGLIMITE,
    TABSEGTABELA,
)


class Restseg(RegisterFile):
    """
    Armazena as tabelas de segurança por segmentos (`restseg.dat`) do DESSEM.
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [TABSEGINDICE, TABSEGTABELA, TABSEGLIMITE, TABSEGCELULA]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def indice(
        self,
        codigo_tabela: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[TABSEGINDICE, List[TABSEGINDICE], pd.DataFrame]]:
        """
        Obtém um ou mais registros `TABSEG INDICE`.

        :param codigo_tabela: código identificador da tabela
        :type codigo_tabela: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`TABSEGINDICE` | list[:class:`TABSEGINDICE`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            TABSEGINDICE,
            codigo_tabela=codigo_tabela,
            df=df,
        )

    def tabela(
        self,
        codigo_tabela: Optional[int] = None,
        tipo_variavel: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[TABSEGTABELA, List[TABSEGTABELA], pd.DataFrame]]:
        """
        Obtém um ou mais registros `TABSEG TABELA`.

        :param codigo_tabela: código identificador da tabela
        :type codigo_tabela: int | None
        :param tipo_variavel: papel da variável (`CONTR`/`PARAM`)
        :type tipo_variavel: str | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`TABSEGTABELA` | list[:class:`TABSEGTABELA`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            TABSEGTABELA,
            codigo_tabela=codigo_tabela,
            tipo_variavel=tipo_variavel,
            df=df,
        )

    def limite(
        self,
        codigo_tabela: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[TABSEGLIMITE, List[TABSEGLIMITE], pd.DataFrame]]:
        """
        Obtém um ou mais registros `TABSEG LIMITE`.

        :param codigo_tabela: código identificador da tabela
        :type codigo_tabela: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`TABSEGLIMITE` | list[:class:`TABSEGLIMITE`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            TABSEGLIMITE,
            codigo_tabela=codigo_tabela,
            df=df,
        )

    def celula(
        self,
        codigo_tabela: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[TABSEGCELULA, List[TABSEGCELULA], pd.DataFrame]]:
        """
        Obtém um ou mais registros `TABSEG CELULA`.

        :param codigo_tabela: código identificador da tabela
        :type codigo_tabela: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`TABSEGCELULA` | list[:class:`TABSEGCELULA`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            TABSEGCELULA,
            codigo_tabela=codigo_tabela,
            df=df,
        )
