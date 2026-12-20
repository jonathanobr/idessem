from typing import Optional

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class MAPFCFTVIAG(Register):
    """
    Registro `MAPFCF TVIAG` que mapeia usinas com tempo de viagem na FCF.
    """

    IDENTIFIER = "MAPFCF  TVIAG"
    IDENTIFIER_DIGITS = 13
    LINE = Line(
        [
            IntegerField(3, 16),
            IntegerField(3, 20),
        ]
    )

    @property
    def indice(self) -> Optional[int]:
        """
        O índice sequencial do registro.

        :return: O índice.
        :rtype: int | None
        """
        return self.data[0]

    @indice.setter
    def indice(self, i: int) -> None:
        self.data[0] = i

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica.

        :return: O código da usina.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[1] = c


class MAPFCFSISGNL(Register):
    """
    Registro `MAPFCF SISGNL` que mapeia subsistemas com térmicas GNL na FCF.
    """

    IDENTIFIER = "MAPFCF  SISGNL"
    IDENTIFIER_DIGITS = 14
    LINE = Line(
        [
            IntegerField(3, 15),
            IntegerField(3, 19),
            IntegerField(3, 23),
            IntegerField(3, 27),
        ]
    )

    @property
    def indice(self) -> Optional[int]:
        """
        O índice sequencial do subsistema GNL.

        :return: O índice.
        :rtype: int | None
        """
        return self.data[0]

    @indice.setter
    def indice(self, i: int) -> None:
        self.data[0] = i

    @property
    def codigo_submercado(self) -> Optional[int]:
        """
        O código do submercado.

        :return: O código do submercado.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[1] = s

    @property
    def numero_lags(self) -> Optional[int]:
        """
        O número de lags de despacho antecipado.

        :return: O número de lags.
        :rtype: int | None
        """
        return self.data[2]

    @numero_lags.setter
    def numero_lags(self, n: int) -> None:
        self.data[2] = n

    @property
    def numero_patamares(self) -> Optional[int]:
        """
        O número de patamares de carga.

        :return: O número de patamares.
        :rtype: int | None
        """
        return self.data[3]

    @numero_patamares.setter
    def numero_patamares(self, n: int) -> None:
        self.data[3] = n


class MAPFCFDURPAT(Register):
    """
    Registro `MAPFCF DURPAT` com durações dos patamares futuros na FCF.
    """

    IDENTIFIER = "MAPFCF  DURPAT"
    IDENTIFIER_DIGITS = 14
    LINE = Line(
        [
            IntegerField(3, 15),
            IntegerField(3, 19),
            FloatField(10, 24, decimal_digits=2),
        ]
    )

    @property
    def lag(self) -> Optional[int]:
        """
        O índice do lag.

        :return: O lag.
        :rtype: int | None
        """
        return self.data[0]

    @lag.setter
    def lag(self, v: int) -> None:
        self.data[0] = v

    @property
    def patamar(self) -> Optional[int]:
        """
        O índice do patamar.

        :return: O patamar.
        :rtype: int | None
        """
        return self.data[1]

    @patamar.setter
    def patamar(self, p: int) -> None:
        self.data[1] = p

    @property
    def duracao(self) -> Optional[float]:
        """
        A duração do patamar em horas.

        :return: A duração em horas.
        :rtype: float | None
        """
        return self.data[2]

    @duracao.setter
    def duracao(self, d: float) -> None:
        self.data[2] = d


class MAPFCFCGTMIN(Register):
    """
    Registro `MAPFCF CGTMIN` com custo de geração térmica mínima futura.
    """

    IDENTIFIER = "MAPFCF  CGTMIN"
    IDENTIFIER_DIGITS = 14
    LINE = Line(
        [
            FloatField(10, 15, decimal_digits=2),
        ]
    )

    @property
    def custo_geracao_termica_minima(self) -> Optional[float]:
        """
        O custo de geração térmica mínima futura.

        :return: O custo.
        :rtype: float | None
        """
        return self.data[0]

    @custo_geracao_termica_minima.setter
    def custo_geracao_termica_minima(self, c: float) -> None:
        self.data[0] = c


class FCFFIX(Register):
    """
    Registro `FCFFIX` de abatimentos futuros na FCF.
    """

    IDENTIFIER = "FCFFIX"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            LiteralField(6, 7),
            IntegerField(4, 13),
            LiteralField(6, 18),
            IntegerField(3, 25),
            IntegerField(3, 29),
            FloatField(10, 33, decimal_digits=2),
            LiteralField(60, 44),
        ]
    )

    @property
    def tipo_entidade(self) -> Optional[str]:
        """
        O tipo da entidade (ex.: `USIT`).

        :return: O tipo da entidade.
        :rtype: str | None
        """
        return self.data[0]

    @tipo_entidade.setter
    def tipo_entidade(self, t: str) -> None:
        self.data[0] = t

    @property
    def codigo_entidade(self) -> Optional[int]:
        """
        O código da entidade.

        :return: O código.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_entidade.setter
    def codigo_entidade(self, c: int) -> None:
        self.data[1] = c

    @property
    def variavel(self) -> Optional[str]:
        """
        O nome da variável (ex.: `GTERF`).

        :return: A variável.
        :rtype: str | None
        """
        return self.data[2]

    @variavel.setter
    def variavel(self, v: str) -> None:
        self.data[2] = v

    @property
    def lag(self) -> Optional[int]:
        """
        O índice do lag.

        :return: O lag.
        :rtype: int | None
        """
        return self.data[3]

    @lag.setter
    def lag(self, v: int) -> None:
        self.data[3] = v

    @property
    def patamar(self) -> Optional[int]:
        """
        O índice do patamar.

        :return: O patamar.
        :rtype: int | None
        """
        return self.data[4]

    @patamar.setter
    def patamar(self, p: int) -> None:
        self.data[4] = p

    @property
    def valor(self) -> Optional[float]:
        """
        O valor fixado.

        :return: O valor.
        :rtype: float | None
        """
        return self.data[5]

    @valor.setter
    def valor(self, v: float) -> None:
        self.data[5] = v

    @property
    def justificativa(self) -> Optional[str]:
        """
        A justificativa textual do registro.

        :return: A justificativa.
        :rtype: str | None
        """
        return self.data[6]

    @justificativa.setter
    def justificativa(self, j: str) -> None:
        self.data[6] = j


class BENFUT(Register):
    """
    Registro `BENFUT` com CMO médio futuro por submercado e estágio.
    """

    IDENTIFIER = "BENFUT"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            IntegerField(3, 7),
            IntegerField(3, 11),
            FloatField(10, 15, decimal_digits=2),
        ]
    )

    @property
    def codigo_submercado(self) -> Optional[int]:
        """
        O código do submercado.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_submercado.setter
    def codigo_submercado(self, s: int) -> None:
        self.data[0] = s

    @property
    def estagio(self) -> Optional[int]:
        """
        O índice do estágio.

        :return: O estágio.
        :rtype: int | None
        """
        return self.data[1]

    @estagio.setter
    def estagio(self, e: int) -> None:
        self.data[1] = e

    @property
    def cmo_medio(self) -> Optional[float]:
        """
        O CMO médio futuro do DECOMP.

        :return: O CMO médio.
        :rtype: float | None
        """
        return self.data[2]

    @cmo_medio.setter
    def cmo_medio(self, v: float) -> None:
        self.data[2] = v
