from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.dessem.modelos.curvtviag import CURVTV


class Curvtviag(RegisterFile):
    """
    Armazena as curvas de propagação do tempo de viagem do DESSEM
    (`curvtviag.dat`).
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [CURVTV]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def curvtv(
        self,
        codigo_usina_montante: Optional[int] = None,
        codigo_elemento_jusante: Optional[int] = None,
        tipo_elemento_jusante: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[CURVTV, List[CURVTV], pd.DataFrame]]:
        """
        Obtém um ou mais registros `CURVTV` do arquivo :class:`Curvtviag`.

        :param codigo_usina_montante: código da UHE de montante
        :type codigo_usina_montante: int | None
        :param codigo_elemento_jusante: código do elemento de jusante
        :type codigo_elemento_jusante: int | None
        :param tipo_elemento_jusante: tipo do elemento de jusante (`H`/`S`)
        :type tipo_elemento_jusante: str | None
        :param df: ignorar os filtros e retornar todos os registros
            como um DataFrame
        :type df: bool

        :return: Um ou mais registros, se existirem.
        :rtype: :class:`CURVTV` | list[:class:`CURVTV`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            CURVTV,
            codigo_usina_montante=codigo_usina_montante,
            codigo_elemento_jusante=codigo_elemento_jusante,
            tipo_elemento_jusante=tipo_elemento_jusante,
            df=df,
        )
