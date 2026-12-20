from typing import Optional

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class CURVTV(Register):
    """
    Registro que define um ponto da curva de propagação do tempo de viagem
    (`curvtviag.dat`).
    """

    IDENTIFIER = "CURVTV"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            IntegerField(4, 8),
            IntegerField(4, 13),
            LiteralField(1, 19),
            IntegerField(10, 24),
            FloatField(10, 34, decimal_digits=2),
        ]
    )

    @property
    def codigo_usina_montante(self) -> Optional[int]:
        """
        O código da UHE de montante.

        :return: O código da usina.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_montante.setter
    def codigo_usina_montante(self, u: int) -> None:
        self.data[0] = u

    @property
    def codigo_elemento_jusante(self) -> Optional[int]:
        """
        O código do elemento de jusante.

        :return: O código do elemento.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_elemento_jusante.setter
    def codigo_elemento_jusante(self, u: int) -> None:
        self.data[1] = u

    @property
    def tipo_elemento_jusante(self) -> Optional[str]:
        """
        O tipo do elemento de jusante (`H` = usina, `S` = seção de rio).

        :return: O tipo do elemento.
        :rtype: str | None
        """
        return self.data[2]

    @tipo_elemento_jusante.setter
    def tipo_elemento_jusante(self, t: str) -> None:
        self.data[2] = t

    @property
    def hora(self) -> Optional[int]:
        """
        A hora de atraso na curva de propagação.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[3]

    @hora.setter
    def hora(self, h: int) -> None:
        self.data[3] = h

    @property
    def percentual_acumulado(self) -> Optional[float]:
        """
        O percentual acumulado de chegada da defluência.

        :return: O percentual acumulado.
        :rtype: float | None
        """
        return self.data[4]

    @percentual_acumulado.setter
    def percentual_acumulado(self, p: float) -> None:
        self.data[4] = p
