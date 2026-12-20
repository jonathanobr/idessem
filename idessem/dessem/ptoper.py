from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.dessem.modelos.ptoper import PTOPER


class Ptoper(RegisterFile):
    """
    Armazena os pontos de operação fixados para entidades do DESSEM
    (`ptoper.dat`).
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [PTOPER]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def ptoper(
        self,
        tipo_entidade: Optional[str] = None,
        codigo_entidade: Optional[int] = None,
        variavel: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[PTOPER, List[PTOPER], pd.DataFrame]]:
        """
        Obtém um ou mais registros `PTOPER` do arquivo :class:`Ptoper`.

        :param tipo_entidade: tipo da entidade (ex.: `USIT`)
        :type tipo_entidade: str | None
        :param codigo_entidade: código identificador da entidade
        :type codigo_entidade: int | None
        :param variavel: nome da variável fixada (ex.: `GERA`)
        :type variavel: str | None
        :param df: ignorar os filtros e retornar todos os registros
            como um DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`PTOPER` | list[:class:`PTOPER`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            PTOPER,
            tipo_entidade=tipo_entidade,
            codigo_entidade=codigo_entidade,
            variavel=variavel,
            df=df,
        )
