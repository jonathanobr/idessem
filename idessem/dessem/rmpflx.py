from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.dessem.modelos.rmpflx import RMPFLXLIMI, RMPFLXREST


class Rmpflx(RegisterFile):
    """
    Armazena as restrições de rampa de fluxo do DESSEM (`rmpflx.dat`).
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [RMPFLXREST, RMPFLXLIMI]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def rest(
        self,
        codigo_restricao: Optional[int] = None,
        tipo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[RMPFLXREST, List[RMPFLXREST], pd.DataFrame]]:
        """
        Obtém um ou mais registros `RMPFLX REST` do arquivo :class:`Rmpflx`.

        :param codigo_restricao: código da restrição elétrica ou DREF
        :type codigo_restricao: int | None
        :param tipo_restricao: tipo da restrição (`1` = RE, `0` = DREF)
        :type tipo_restricao: int | None
        :param df: ignorar os filtros e retornar todos os registros
            como um DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RMPFLXREST` | list[:class:`RMPFLXREST`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RMPFLXREST,
            codigo_restricao=codigo_restricao,
            tipo_restricao=tipo_restricao,
            df=df,
        )

    def limi(
        self,
        codigo_restricao: Optional[int] = None,
        tipo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[RMPFLXLIMI, List[RMPFLXLIMI], pd.DataFrame]]:
        """
        Obtém um ou mais registros `RMPFLX LIMI` do arquivo :class:`Rmpflx`.

        :param codigo_restricao: código da restrição elétrica ou DREF
        :type codigo_restricao: int | None
        :param tipo_restricao: tipo da restrição (`1` = RE, `0` = DREF)
        :type tipo_restricao: int | None
        :param df: ignorar os filtros e retornar todos os registros
            como um DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RMPFLXLIMI` | list[:class:`RMPFLXLIMI`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RMPFLXLIMI,
            codigo_restricao=codigo_restricao,
            tipo_restricao=tipo_restricao,
            df=df,
        )
