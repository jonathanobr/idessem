from typing import Any, List, Optional, Type, TypeVar, Union

import pandas as pd  # type: ignore
from cfinterface.components.register import Register
from cfinterface.files.registerfile import RegisterFile

from idessem.libs.modelos.restricao_eletrica import (
    AliasEletrico,
    AliasEletricoValorPeriodoPatamar,
    ExpressaoEletrica,
    ReFormula,
    ReHorizPer,
    ReLimFormPerPat,
    RestricaoEletricaFormula,
    RestricaoEletricaHorizontePeriodo,
    RestricaoEletricaInequacao,
    RestricaoEletricaLimitesFormulaPeriodoPatamar,
    RestricaoEletricaViolacao,
)


class RestricaoEletrica(RegisterFile):
    """
    Armazena dados tabulares de restrições elétricas em formato CSV da LIBS
    (`lib_restricao-eletrica-especial.csv` e dialeto compacto
    `restricao-eletrica.csv`). Não avalia expressões simbólicas.
    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [
        RestricaoEletricaLimitesFormulaPeriodoPatamar,
        RestricaoEletricaHorizontePeriodo,
        RestricaoEletricaInequacao,
        RestricaoEletricaViolacao,
        RestricaoEletricaFormula,
        AliasEletricoValorPeriodoPatamar,
        AliasEletrico,
        ExpressaoEletrica,
        ReLimFormPerPat,
        ReHorizPer,
        ReFormula,
    ]

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
        return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def alias_eletrico(
        self,
        codigo_alias: Optional[int] = None,
        nome: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[AliasEletrico, List[AliasEletrico], pd.DataFrame]]:
        """
        Obtém registros `ALIAS-ELETRICO`.

        :param codigo_alias: código do alias
        :type codigo_alias: int | None
        :param nome: nome do alias
        :type nome: str | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`AliasEletrico` | list[:class:`AliasEletrico`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            AliasEletrico, codigo_alias=codigo_alias, nome=nome, df=df
        )

    def alias_eletrico_valor(
        self,
        codigo_alias: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[
            AliasEletricoValorPeriodoPatamar,
            List[AliasEletricoValorPeriodoPatamar],
            pd.DataFrame,
        ]
    ]:
        """
        Obtém registros `ALIAS-ELETRICO-VALOR-PERIODO-PATAMAR`.

        :param codigo_alias: código do alias
        :type codigo_alias: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`AliasEletricoValorPeriodoPatamar` | list[:class:`AliasEletricoValorPeriodoPatamar`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            AliasEletricoValorPeriodoPatamar,
            codigo_alias=codigo_alias,
            df=df,
        )

    def expressao_eletrica(
        self,
        codigo_expressao: Optional[int] = None,
        nome: Optional[str] = None,
        df: bool = False,
    ) -> Optional[
        Union[ExpressaoEletrica, List[ExpressaoEletrica], pd.DataFrame]
    ]:
        """
        Obtém registros `EXPRESSAO-ELETRICA`.

        :param codigo_expressao: código da expressão
        :type codigo_expressao: int | None
        :param nome: nome da expressão
        :type nome: str | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ExpressaoEletrica` | list[:class:`ExpressaoEletrica`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ExpressaoEletrica,
            codigo_expressao=codigo_expressao,
            nome=nome,
            df=df,
        )

    def restricao_eletrica_formula(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[
            RestricaoEletricaFormula,
            List[RestricaoEletricaFormula],
            pd.DataFrame,
        ]
    ]:
        """
        Obtém registros `RESTRICAO-ELETRICA-FORMULA`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RestricaoEletricaFormula` | list[:class:`RestricaoEletricaFormula`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RestricaoEletricaFormula,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def restricao_eletrica_horizonte(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[
            RestricaoEletricaHorizontePeriodo,
            List[RestricaoEletricaHorizontePeriodo],
            pd.DataFrame,
        ]
    ]:
        """
        Obtém registros `RESTRICAO-ELETRICA-HORIZONTE-PERIODO`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RestricaoEletricaHorizontePeriodo` | list[:class:`RestricaoEletricaHorizontePeriodo`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RestricaoEletricaHorizontePeriodo,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def restricao_eletrica_inequacao(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[
            RestricaoEletricaInequacao,
            List[RestricaoEletricaInequacao],
            pd.DataFrame,
        ]
    ]:
        """
        Obtém registros `RESTRICAO-ELETRICA-INEQUACAO`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RestricaoEletricaInequacao` | list[:class:`RestricaoEletricaInequacao`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RestricaoEletricaInequacao,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def restricao_eletrica_limites(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[
            RestricaoEletricaLimitesFormulaPeriodoPatamar,
            List[RestricaoEletricaLimitesFormulaPeriodoPatamar],
            pd.DataFrame,
        ]
    ]:
        """
        Obtém registros `RESTRICAO-ELETRICA-LIMITES-FORMULA-PERIODO-PATAMAR`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RestricaoEletricaLimitesFormulaPeriodoPatamar` | list[:class:`RestricaoEletricaLimitesFormulaPeriodoPatamar`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RestricaoEletricaLimitesFormulaPeriodoPatamar,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def restricao_eletrica_violacao(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[
            RestricaoEletricaViolacao,
            List[RestricaoEletricaViolacao],
            pd.DataFrame,
        ]
    ]:
        """
        Obtém registros `RESTRICAO-ELETRICA-VIOLACAO`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`RestricaoEletricaViolacao` | list[:class:`RestricaoEletricaViolacao`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            RestricaoEletricaViolacao,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def re_formula(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[ReFormula, List[ReFormula], pd.DataFrame]]:
        """
        Obtém registros compactos `RE`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ReFormula` | list[:class:`ReFormula`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ReFormula,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def re_horiz_per(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[ReHorizPer, List[ReHorizPer], pd.DataFrame]]:
        """
        Obtém registros compactos `RE-HORIZ-PER`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ReHorizPer` | list[:class:`ReHorizPer`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ReHorizPer,
            codigo_restricao=codigo_restricao,
            df=df,
        )

    def re_lim_form_per_pat(
        self,
        codigo_restricao: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[ReLimFormPerPat, List[ReLimFormPerPat], pd.DataFrame]]:
        """
        Obtém registros compactos `RE-LIM-FORM-PER-PAT`.

        :param codigo_restricao: código da restrição
        :type codigo_restricao: int | None
        :param df: retornar como DataFrame
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ReLimFormPerPat` | list[:class:`ReLimFormPerPat`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ReLimFormPerPat,
            codigo_restricao=codigo_restricao,
            df=df,
        )
