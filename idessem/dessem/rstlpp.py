from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.dessem.modelos.rstlpp import (
    ADICRS,
    PARAM,
    RESLPP,
    RSTSEG,
    VPARM,
)


class Rstlpp(RegisterFile):
    """
    Armazena as restrições lineares por partes (`rstlpp.dat`) do DESSEM.
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [RSTSEG, ADICRS, PARAM, VPARM, RESLPP]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def rstseg(
        self,
        codigo_restricao: Optional[int] = None,
        mnemonico_grupo: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[RSTSEG, List[RSTSEG], pd.DataFrame]]:
        """
        Obtém um ou mais registros `RSTSEG` do arquivo :class:`Rstlpp`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param mnemonico_grupo: mnemônico do grupo
        :type mnemonico_grupo: str | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RSTSEG` | list[:class:`RSTSEG`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RSTSEG,
            codigo_restricao=codigo_restricao,
            mnemonico_grupo=mnemonico_grupo,
            df=df,
        )

    def adicrs(
        self,
        codigo_restricao: Optional[int] = None,
        mnemonico_grupo: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[ADICRS, List[ADICRS], pd.DataFrame]]:
        """
        Obtém um ou mais registros `ADICRS` do arquivo :class:`Rstlpp`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param mnemonico_grupo: mnemônico do grupo
        :type mnemonico_grupo: str | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ADICRS` | list[:class:`ADICRS`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ADICRS,
            codigo_restricao=codigo_restricao,
            mnemonico_grupo=mnemonico_grupo,
            df=df,
        )

    def param(
        self,
        codigo_restricao: Optional[int] = None,
        tipo_parametro: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[PARAM, List[PARAM], pd.DataFrame]]:
        """
        Obtém um ou mais registros `PARAM` do arquivo :class:`Rstlpp`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param tipo_parametro: tipo do parâmetro
        :type tipo_parametro: str | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PARAM` | list[:class:`PARAM`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PARAM,
            codigo_restricao=codigo_restricao,
            tipo_parametro=tipo_parametro,
            df=df,
        )

    def vparm(
        self,
        codigo_restricao: Optional[int] = None,
        indice_faixa: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[VPARM, List[VPARM], pd.DataFrame]]:
        """
        Obtém um ou mais registros `VPARM` do arquivo :class:`Rstlpp`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param indice_faixa: índice da faixa
        :type indice_faixa: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`VPARM` | list[:class:`VPARM`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            VPARM,
            codigo_restricao=codigo_restricao,
            indice_faixa=indice_faixa,
            df=df,
        )

    def reslpp(
        self,
        codigo_restricao: Optional[int] = None,
        indice_faixa: Optional[int] = None,
        indice_corte: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[RESLPP, List[RESLPP], pd.DataFrame]]:
        """
        Obtém um ou mais registros `RESLPP` do arquivo :class:`Rstlpp`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param indice_faixa: índice da faixa
        :type indice_faixa: int | None
        :param indice_corte: índice do corte
        :type indice_corte: int | None
        :param df: retornar os registros como DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RESLPP` | list[:class:`RESLPP`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RESLPP,
            codigo_restricao=codigo_restricao,
            indice_faixa=indice_faixa,
            indice_corte=indice_corte,
            df=df,
        )
