from idessem.dessem.modelos.renovaveis import (
    ARMAZENAMENTOCAD,
    ARMAZENAMENTOINIC,
    ARMAZENAMENTOLIMITES,
    EOLICA,
    EOLICABARRA,
    EOLICASUBM,
    EOLICAGERACAO,
    SOLAR,
    SOLARBARRA,
    SOLARSUBM,
    SOLARGERACAO,
)
import pandas as pd  # type: ignore
from cfinterface.files.registerfile import RegisterFile
from typing import Any, Type, List, Optional, TypeVar, Union
from cfinterface.components.register import Register


class Renovaveis(RegisterFile):
    """
    Armazena os dados de entrada do DESSEM associados a geração de renováveis
    e fontes não simuladas.

    Esta classe lida com as informações de entrada fornecidas ao
    DESSEM no `renovaveis.dat`. Possui métodos para acessar individualmente
    cada registro, editá-lo e também cria alguns novos registros.

    """

    T = TypeVar("T", bound=Register)

    REGISTERS = [
        ARMAZENAMENTOLIMITES,
        ARMAZENAMENTOINIC,
        ARMAZENAMENTOCAD,
        SOLARGERACAO,
        SOLARBARRA,
        SOLARSUBM,
        SOLAR,
        EOLICAGERACAO,
        EOLICABARRA,
        EOLICASUBM,
        EOLICA,
    ]

    def __init__(self, data: Any = ...) -> None:
        super().__init__(data)

    def __registros_ou_df(
        self, t: Type[T], **kwargs: Any
    ) -> Optional[Union[T, List[T], pd.DataFrame]]:
        if kwargs.get("df"):
            return self._as_df(t)
        else:
            kwargs_sem_df = {k: v for k, v in kwargs.items() if k != "df"}
            return self.data.get_registers_of_type(t, **kwargs_sem_df)

    def eolica(
        self,
        codigo_usina: Optional[int] = None,
        nome_usina: Optional[str] = None,
        constrained_off: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[EOLICA, List[EOLICA], pd.DataFrame]]:
        """
        Obtém um registro que define as usinas não simuladas existentes
        no caso.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param nome_usina: o nome da usina
        :type nome_usina: str | None
        :param constrained_off: a consideração de constrained-off na usina
        :type constrained_off: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`EOLICA` | list[:class:`EOLICA`] | :class:`pd.DataFrame` | None
        """

        return self.__registros_ou_df(
            EOLICA,
            codigo_usina=codigo_usina,
            nome_usina=nome_usina,
            constrained_off=constrained_off,
            df=df,
        )

    def eolicabarra(
        self,
        codigo_usina: Optional[int] = None,
        codigo_barra: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[EOLICABARRA, List[EOLICABARRA], pd.DataFrame]]:
        """
        Obtém um registro que define as relações entre usinas não simuladas
        e barras do sistema.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param codigo_barra: o código identificador da barra
        :type codigo_barra: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`EOLICABARRA` | list[:class:`EOLICABARRA`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            EOLICABARRA,
            codigo_usina=codigo_usina,
            codigo_barra=codigo_barra,
            df=df,
        )

    def eolicasubm(
        self,
        codigo_usina: Optional[int] = None,
        submercado: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[EOLICASUBM, List[EOLICASUBM], pd.DataFrame]]:
        """
        Obtém um registro que define as relações entre usinas não simuladas
        e os submercados.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param submercado: o nome do submercado a qual a usina pertence
        :type submercado: str | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`EOLICASUBM` | list[:class:`EOLICASUBM`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            EOLICASUBM, codigo_usina=codigo_usina, submercado=submercado, df=df
        )

    def eolica_geracao(
        self,
        codigo_usina: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[EOLICAGERACAO, List[EOLICAGERACAO], pd.DataFrame]]:
        """
        Obtém um registro que define a geração prevista das usinas não
        simuladas para o estudo.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`EOLICAGERACAO` | list[:class:`EOLICAGERACAO`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            EOLICAGERACAO, codigo_usina=codigo_usina, df=df
        )

    def solar(
        self,
        codigo_usina: Optional[int] = None,
        nome_usina: Optional[str] = None,
        constrained_off: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[SOLAR, List[SOLAR], pd.DataFrame]]:
        """
        Obtém um ou mais registros de cadastro de usinas solares existentes
        no caso.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param nome_usina: o nome da usina
        :type nome_usina: str | None
        :param constrained_off: a consideração de constrained-off na usina
        :type constrained_off: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`SOLAR` | list[:class:`SOLAR`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            SOLAR,
            codigo_usina=codigo_usina,
            nome_usina=nome_usina,
            constrained_off=constrained_off,
            df=df,
        )

    def solarbarra(
        self,
        codigo_usina: Optional[int] = None,
        codigo_barra: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[SOLARBARRA, List[SOLARBARRA], pd.DataFrame]]:
        """
        Obtém um ou mais registros que definem as relações entre usinas
        solares e barras do sistema.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param codigo_barra: o código identificador da barra
        :type codigo_barra: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`SOLARBARRA` | list[:class:`SOLARBARRA`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            SOLARBARRA,
            codigo_usina=codigo_usina,
            codigo_barra=codigo_barra,
            df=df,
        )

    def solarsubm(
        self,
        codigo_usina: Optional[int] = None,
        submercado: Optional[str] = None,
        df: bool = False,
    ) -> Optional[Union[SOLARSUBM, List[SOLARSUBM], pd.DataFrame]]:
        """
        Obtém um ou mais registros que definem as relações entre usinas
        solares e os submercados.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param submercado: o nome do submercado a qual a usina pertence
        :type submercado: str | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`SOLARSUBM` | list[:class:`SOLARSUBM`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            SOLARSUBM,
            codigo_usina=codigo_usina,
            submercado=submercado,
            df=df,
        )

    def solar_geracao(
        self,
        codigo_usina: Optional[int] = None,
        df: bool = False,
    ) -> Optional[Union[SOLARGERACAO, List[SOLARGERACAO], pd.DataFrame]]:
        """
        Obtém um ou mais registros que definem a geração prevista das
        usinas solares para o estudo.

        :param codigo_usina: o código identificador da usina
        :type codigo_usina: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`SOLARGERACAO` | list[:class:`SOLARGERACAO`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            SOLARGERACAO,
            codigo_usina=codigo_usina,
            df=df,
        )

    def armazenamento_cad(
        self,
        codigo_bateria: Optional[int] = None,
        nome_bateria: Optional[str] = None,
        submercado: Optional[str] = None,
        df: bool = False,
    ) -> Optional[
        Union[ARMAZENAMENTOCAD, List[ARMAZENAMENTOCAD], pd.DataFrame]
    ]:
        """
        Obtém um ou mais registros de cadastro de unidades de armazenamento
        (`ARMAZENAMENTO-CAD`) existentes no estudo.

        :param codigo_bateria: o código identificador da bateria
        :type codigo_bateria: int | None
        :param nome_bateria: o nome da bateria
        :type nome_bateria: str | None
        :param submercado: a sigla do submercado
        :type submercado: str | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ARMAZENAMENTOCAD` | list[:class:`ARMAZENAMENTOCAD`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ARMAZENAMENTOCAD,
            codigo_bateria=codigo_bateria,
            nome_bateria=nome_bateria,
            submercado=submercado,
            df=df,
        )

    def armazenamento_inic(
        self,
        codigo_bateria: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[ARMAZENAMENTOINIC, List[ARMAZENAMENTOINIC], pd.DataFrame]
    ]:
        """
        Obtém um ou mais registros de estado de carga inicial de unidades de
        armazenamento (`ARMAZENAMENTO-INIC`) existentes no estudo.

        :param codigo_bateria: o código identificador da bateria
        :type codigo_bateria: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ARMAZENAMENTOINIC` | list[:class:`ARMAZENAMENTOINIC`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ARMAZENAMENTOINIC,
            codigo_bateria=codigo_bateria,
            df=df,
        )

    def armazenamento_limites(
        self,
        codigo_bateria: Optional[int] = None,
        tipo_limite: Optional[int] = None,
        df: bool = False,
    ) -> Optional[
        Union[ARMAZENAMENTOLIMITES, List[ARMAZENAMENTOLIMITES], pd.DataFrame]
    ]:
        """
        Obtém um ou mais registros de limites operativos de unidades de
        armazenamento (`ARMAZENAMENTO-LIMITES`) existentes no estudo.

        :param codigo_bateria: o código identificador da bateria
        :type codigo_bateria: int | None
        :param tipo_limite: o tipo do limite operativo
        :type tipo_limite: int | None
        :param df: retorna os registros em um `pd.DataFrame`
            (somente leitura)
        :type df: bool
        :return: Um ou mais registros, se existirem.
        :rtype: :class:`ARMAZENAMENTOLIMITES` | list[:class:`ARMAZENAMENTOLIMITES`] | :class:`pd.DataFrame` | None
        """
        return self.__registros_ou_df(
            ARMAZENAMENTOLIMITES,
            codigo_bateria=codigo_bateria,
            tipo_limite=tipo_limite,
            df=df,
        )
