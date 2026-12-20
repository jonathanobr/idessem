from typing import Optional

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class PeeCad(Register):
    """
    Registro de cadastro de parque eólico equivalente (`PEE-CAD`).
    """

    IDENTIFIER = "PEE-CAD"
    IDENTIFIER_DIGITS = 7
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=60),
        ],
        delimiter=";",
    )

    @property
    def codigo_pee(self) -> Optional[int]:
        """
        O código do parque eólico equivalente.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_pee.setter
    def codigo_pee(self, c: int) -> None:
        self.data[0] = c

    @property
    def nome(self) -> Optional[str]:
        """
        O nome do parque eólico equivalente.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @nome.setter
    def nome(self, n: str) -> None:
        self.data[1] = n


class PeeConfigPer(Register):
    """
    Registro de configuração por período (`PEE-CONFIG-PER`).
    """

    IDENTIFIER = "PEE-CONFIG-PER"
    IDENTIFIER_DIGITS = 14
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            LiteralField(size=20),
        ],
        delimiter=";",
    )

    @property
    def codigo_pee(self) -> Optional[int]:
        """
        O código do parque eólico equivalente.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_pee.setter
    def codigo_pee(self, c: int) -> None:
        self.data[0] = c

    @property
    def periodo_inicial(self) -> Optional[str]:
        """
        O período inicial.

        :return: O período inicial.
        :rtype: str | None
        """
        return self.data[1]

    @periodo_inicial.setter
    def periodo_inicial(self, p: str) -> None:
        self.data[1] = p

    @property
    def periodo_final(self) -> Optional[str]:
        """
        O período final.

        :return: O período final.
        :rtype: str | None
        """
        return self.data[2]

    @periodo_final.setter
    def periodo_final(self, p: str) -> None:
        self.data[2] = p

    @property
    def configuracao(self) -> Optional[str]:
        """
        O modo de configuração do PEE (ex.: `fixo`).

        :return: A configuração.
        :rtype: str | None
        """
        return self.data[3]

    @configuracao.setter
    def configuracao(self, v: str) -> None:
        self.data[3] = v


class PeeSubm(Register):
    """
    Registro de associação de PEE a submercado (`PEE-SUBM`).
    """

    IDENTIFIER = "PEE-SUBM"
    IDENTIFIER_DIGITS = 8
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=10),
        ],
        delimiter=";",
    )

    @property
    def codigo_pee(self) -> Optional[int]:
        """
        O código do parque eólico equivalente.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_pee.setter
    def codigo_pee(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_submercado(self) -> Optional[str]:
        """
        O código ou sigla do submercado.

        :return: O submercado.
        :rtype: str | None
        """
        return self.data[1]

    @codigo_submercado.setter
    def codigo_submercado(self, s: str) -> None:
        self.data[1] = s


class PeePotInstPer(Register):
    """
    Registro de potência instalada por período (`PEE-POT-INST-PER`).
    """

    IDENTIFIER = "PEE-POT-INST-PER"
    IDENTIFIER_DIGITS = 16
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            FloatField(size=16, decimal_digits=4),
        ],
        delimiter=";",
    )

    @property
    def codigo_pee(self) -> Optional[int]:
        """
        O código do parque eólico equivalente.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_pee.setter
    def codigo_pee(self, c: int) -> None:
        self.data[0] = c

    @property
    def periodo_inicial(self) -> Optional[str]:
        """
        O período inicial.

        :return: O período inicial.
        :rtype: str | None
        """
        return self.data[1]

    @periodo_inicial.setter
    def periodo_inicial(self, p: str) -> None:
        self.data[1] = p

    @property
    def periodo_final(self) -> Optional[str]:
        """
        O período final.

        :return: O período final.
        :rtype: str | None
        """
        return self.data[2]

    @periodo_final.setter
    def periodo_final(self, p: str) -> None:
        self.data[2] = p

    @property
    def potencia_instalada(self) -> Optional[float]:
        """
        A potência instalada em MW.

        :return: A potência instalada.
        :rtype: float | None
        """
        return self.data[3]

    @potencia_instalada.setter
    def potencia_instalada(self, v: float) -> None:
        self.data[3] = v


class PeeGerPerPat(Register):
    """
    Registro de geração prevista por período e patamar (`PEE-GER-PER-PAT`).
    """

    IDENTIFIER = "PEE-GER-PER-PAT"
    IDENTIFIER_DIGITS = 15
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            IntegerField(),
            FloatField(size=16, decimal_digits=5),
        ],
        delimiter=";",
    )

    @property
    def codigo_pee(self) -> Optional[int]:
        """
        O código do parque eólico equivalente.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_pee.setter
    def codigo_pee(self, c: int) -> None:
        self.data[0] = c

    @property
    def periodo_inicial(self) -> Optional[str]:
        """
        O período inicial.

        :return: O período inicial.
        :rtype: str | None
        """
        return self.data[1]

    @periodo_inicial.setter
    def periodo_inicial(self, p: str) -> None:
        self.data[1] = p

    @property
    def periodo_final(self) -> Optional[str]:
        """
        O período final.

        :return: O período final.
        :rtype: str | None
        """
        return self.data[2]

    @periodo_final.setter
    def periodo_final(self, p: str) -> None:
        self.data[2] = p

    @property
    def patamar(self) -> Optional[int]:
        """
        O índice do patamar.

        :return: O patamar.
        :rtype: int | None
        """
        return self.data[3]

    @patamar.setter
    def patamar(self, p: int) -> None:
        self.data[3] = p

    @property
    def geracao(self) -> Optional[float]:
        """
        O valor da geração prevista em MW.

        :return: A geração.
        :rtype: float | None
        """
        return self.data[4]

    @geracao.setter
    def geracao(self, v: float) -> None:
        self.data[4] = v
