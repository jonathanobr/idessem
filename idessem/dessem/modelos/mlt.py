from typing import List

from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.register import Register
from cfinterface.storage import StorageType


class RegistroPostoMlt(Register):
    """
    Registro binário de um posto no arquivo `mlt.dat` (12 inteiros
    `int32` little-endian, um por mês).
    """

    TAMANHO_REGISTRO = 48
    IDENTIFIER = ""
    IDENTIFIER_DIGITS = 0
    LINE = Line(
        [IntegerField(size=4, starting_position=4 * i) for i in range(12)],
        storage=StorageType.BINARY,
    )

    @property
    def valores(self) -> List[int]:
        """
        Os 12 valores mensais de MLT para o posto.

        :return: Lista com os 12 valores mensais.
        :rtype: list[int]
        """
        return [int(v) if v is not None else 0 for v in self.data]

    @valores.setter
    def valores(self, vals: List[int]) -> None:
        self.data = [int(v) for v in vals]
