from typing import Optional, Union

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.register import Register

from idessem.dessem.modelos.componentes.stagedatefield import StageDateField


class RMPFLXREST(Register):
    """
    Registro de condição inicial de rampa de fluxo (`RMPFLX REST`).
    """

    IDENTIFIER = "RMPFLX REST"
    IDENTIFIER_DIGITS = 11
    LINE = Line(
        [
            IntegerField(4, 12),
            FloatField(10, 17, decimal_digits=2),
            IntegerField(1, 28),
        ]
    )

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica ou DREF.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def valor_inicial(self) -> Optional[float]:
        """
        O valor inicial do fluxo.

        :return: O valor inicial.
        :rtype: float | None
        """
        return self.data[1]

    @valor_inicial.setter
    def valor_inicial(self, v: float) -> None:
        self.data[1] = v

    @property
    def tipo_restricao(self) -> Optional[int]:
        """
        O tipo da restrição (`1` = RE, `0`/branco = DREF).

        :return: O tipo.
        :rtype: int | None
        """
        return self.data[2]

    @tipo_restricao.setter
    def tipo_restricao(self, t: int) -> None:
        self.data[2] = t


class RMPFLXLIMI(Register):
    """
    Registro de limites de rampa de fluxo (`RMPFLX LIMI`).
    """

    IDENTIFIER = "RMPFLX LIMI"
    IDENTIFIER_DIGITS = 11
    LINE = Line(
        [
            StageDateField(starting_position=12, special_day_character="I"),
            StageDateField(starting_position=20, special_day_character="F"),
            IntegerField(4, 28),
            FloatField(10, 33, decimal_digits=2),
            FloatField(10, 44, decimal_digits=2),
            IntegerField(1, 55),
        ]
    )

    @property
    def dia_inicial(self) -> Optional[Union[str, int]]:
        """
        O dia inicial.

        :return: O dia.
        :rtype: str | int | None
        """
        return self.data[0][0]

    @dia_inicial.setter
    def dia_inicial(self, n: Union[str, int]) -> None:
        self.data[0][0] = n

    @property
    def hora_inicial(self) -> Optional[int]:
        """
        A hora inicial.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[0][1]

    @hora_inicial.setter
    def hora_inicial(self, n: int) -> None:
        self.data[0][1] = n

    @property
    def meia_hora_inicial(self) -> Optional[int]:
        """
        A meia-hora inicial.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[0][2]

    @meia_hora_inicial.setter
    def meia_hora_inicial(self, n: int) -> None:
        self.data[0][2] = n

    @property
    def dia_final(self) -> Optional[Union[str, int]]:
        """
        O dia final.

        :return: O dia.
        :rtype: str | int | None
        """
        return self.data[1][0]

    @dia_final.setter
    def dia_final(self, n: Union[str, int]) -> None:
        self.data[1][0] = n

    @property
    def hora_final(self) -> Optional[int]:
        """
        A hora final.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[1][1]

    @hora_final.setter
    def hora_final(self, n: int) -> None:
        self.data[1][1] = n

    @property
    def meia_hora_final(self) -> Optional[int]:
        """
        A meia-hora final.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[1][2]

    @meia_hora_final.setter
    def meia_hora_final(self, n: int) -> None:
        self.data[1][2] = n

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica ou DREF.

        :return: O código.
        :rtype: int | None
        """
        return self.data[2]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[2] = c

    @property
    def rampa_descida(self) -> Optional[float]:
        """
        O limite de rampa de decréscimo do fluxo.

        :return: A rampa de descida.
        :rtype: float | None
        """
        return self.data[3]

    @rampa_descida.setter
    def rampa_descida(self, r: float) -> None:
        self.data[3] = r

    @property
    def rampa_subida(self) -> Optional[float]:
        """
        O limite de rampa de acréscimo do fluxo.

        :return: A rampa de subida.
        :rtype: float | None
        """
        return self.data[4]

    @rampa_subida.setter
    def rampa_subida(self, r: float) -> None:
        self.data[4] = r

    @property
    def tipo_restricao(self) -> Optional[int]:
        """
        O tipo da restrição (`1` = RE, `0`/branco = DREF).

        :return: O tipo.
        :rtype: int | None
        """
        return self.data[5]

    @tipo_restricao.setter
    def tipo_restricao(self, t: int) -> None:
        self.data[5] = t
