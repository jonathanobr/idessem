from typing import Optional, Union

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.register import Register

from idessem.dessem.modelos.componentes.stagedatefield import StageDateField


class REPE(Register):
    """
    Registro de reserva de potência em inequações de fluxo (`respotele.dat`).
    """

    IDENTIFIER = "REPE"
    IDENTIFIER_DIGITS = 4
    LINE = Line(
        [
            IntegerField(1, 5),
            IntegerField(4, 7),
            StageDateField(starting_position=12, special_day_character="I"),
            StageDateField(starting_position=20, special_day_character="F"),
            FloatField(10, 28, decimal_digits=2),
        ]
    )

    @property
    def tipo_restricao(self) -> Optional[int]:
        """
        O tipo da restrição (`1` = RE, `0`/branco = DREF).

        :return: O tipo.
        :rtype: int | None
        """
        return self.data[0]

    @tipo_restricao.setter
    def tipo_restricao(self, t: int) -> None:
        self.data[0] = t

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica ou DREF.

        :return: O código.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[1] = c

    @property
    def dia_inicial(self) -> Optional[Union[str, int]]:
        """
        O dia inicial.

        :return: O dia.
        :rtype: str | int | None
        """
        return self.data[2][0]

    @dia_inicial.setter
    def dia_inicial(self, n: Union[str, int]) -> None:
        self.data[2][0] = n

    @property
    def hora_inicial(self) -> Optional[int]:
        """
        A hora inicial.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[2][1]

    @hora_inicial.setter
    def hora_inicial(self, n: int) -> None:
        self.data[2][1] = n

    @property
    def meia_hora_inicial(self) -> Optional[int]:
        """
        A meia-hora inicial.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[2][2]

    @meia_hora_inicial.setter
    def meia_hora_inicial(self, n: int) -> None:
        self.data[2][2] = n

    @property
    def dia_final(self) -> Optional[Union[str, int]]:
        """
        O dia final.

        :return: O dia.
        :rtype: str | int | None
        """
        return self.data[3][0]

    @dia_final.setter
    def dia_final(self, n: Union[str, int]) -> None:
        self.data[3][0] = n

    @property
    def hora_final(self) -> Optional[int]:
        """
        A hora final.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[3][1]

    @hora_final.setter
    def hora_final(self, n: int) -> None:
        self.data[3][1] = n

    @property
    def meia_hora_final(self) -> Optional[int]:
        """
        A meia-hora final.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[3][2]

    @meia_hora_final.setter
    def meia_hora_final(self, n: int) -> None:
        self.data[3][2] = n

    @property
    def reserva_minima(self) -> Optional[float]:
        """
        O valor mínimo de reserva de potência exigido (MW).

        :return: A reserva mínima.
        :rtype: float | None
        """
        return self.data[4]

    @reserva_minima.setter
    def reserva_minima(self, r: float) -> None:
        self.data[4] = r
