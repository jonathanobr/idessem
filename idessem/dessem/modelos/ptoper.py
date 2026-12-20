from typing import Optional, Union

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register

from idessem.dessem.modelos.componentes.stagedatefield import StageDateField


class PTOPER(Register):
    """
    Registro que fixa o ponto de operação de entidades (`ptoper.dat`).
    """

    IDENTIFIER = "PTOPER"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            LiteralField(6, 7),
            IntegerField(4, 13),
            LiteralField(6, 18),
            StageDateField(starting_position=25, special_day_character="I"),
            StageDateField(starting_position=33, special_day_character="F"),
            FloatField(10, 41, 2),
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
        O código identificador da entidade.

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
        O nome da variável fixada (ex.: `GERA`).

        :return: A variável.
        :rtype: str | None
        """
        return self.data[2]

    @variavel.setter
    def variavel(self, v: str) -> None:
        self.data[2] = v

    @property
    def dia_inicial(self) -> Optional[Union[str, int]]:
        """
        O dia inicial.

        :return: O dia.
        :rtype: str | int | None
        """
        return self.data[3][0]

    @dia_inicial.setter
    def dia_inicial(self, n: Union[str, int]) -> None:
        self.data[3][0] = n

    @property
    def hora_inicial(self) -> Optional[int]:
        """
        A hora inicial.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[3][1]

    @hora_inicial.setter
    def hora_inicial(self, n: int) -> None:
        self.data[3][1] = n

    @property
    def meia_hora_inicial(self) -> Optional[int]:
        """
        A meia-hora inicial.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[3][2]

    @meia_hora_inicial.setter
    def meia_hora_inicial(self, n: int) -> None:
        self.data[3][2] = n

    @property
    def dia_final(self) -> Optional[Union[str, int]]:
        """
        O dia final.

        :return: O dia.
        :rtype: str | int | None
        """
        return self.data[4][0]

    @dia_final.setter
    def dia_final(self, n: Union[str, int]) -> None:
        self.data[4][0] = n

    @property
    def hora_final(self) -> Optional[int]:
        """
        A hora final.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[4][1]

    @hora_final.setter
    def hora_final(self, n: int) -> None:
        self.data[4][1] = n

    @property
    def meia_hora_final(self) -> Optional[int]:
        """
        A meia-hora final.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[4][2]

    @meia_hora_final.setter
    def meia_hora_final(self, n: int) -> None:
        self.data[4][2] = n

    @property
    def valor(self) -> Optional[float]:
        """
        O valor fixado para a variável.

        :return: O valor.
        :rtype: float | None
        """
        return self.data[5]

    @valor.setter
    def valor(self, v: float) -> None:
        self.data[5] = v
