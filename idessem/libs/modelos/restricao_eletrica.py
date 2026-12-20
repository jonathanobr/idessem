from typing import Optional

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class _LimitesFormulaBase(Register):
    """
    Classe base para registros de limites de fórmula elétrica LIBS.
    """

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def periodo_inicial(self) -> Optional[str]:
        """
        O período inicial de vigência.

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
        O período final de vigência.

        :return: O período final.
        :rtype: str | None
        """
        return self.data[2]

    @periodo_final.setter
    def periodo_final(self, p: str) -> None:
        self.data[2] = p

    @property
    def patamar(self) -> Optional[str]:
        """
        O patamar de carga (ex.: `1`, `2`, `3`, `NA`).

        :return: O patamar.
        :rtype: str | None
        """
        return self.data[3]

    @patamar.setter
    def patamar(self, p: str) -> None:
        self.data[3] = p

    @property
    def limite_inferior(self) -> Optional[float]:
        """
        O limite inferior da restrição.

        :return: O limite inferior.
        :rtype: float | None
        """
        return self.data[4]

    @limite_inferior.setter
    def limite_inferior(self, v: float) -> None:
        self.data[4] = v

    @property
    def limite_superior(self) -> Optional[float]:
        """
        O limite superior da restrição.

        :return: O limite superior.
        :rtype: float | None
        """
        return self.data[5]

    @limite_superior.setter
    def limite_superior(self, v: float) -> None:
        self.data[5] = v


class _HorizontePeriodoBase(Register):
    """
    Classe base para registros de horizonte de restrição elétrica LIBS.
    """

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def periodo_inicial(self) -> Optional[str]:
        """
        O período inicial de vigência.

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
        O período final de vigência.

        :return: O período final.
        :rtype: str | None
        """
        return self.data[2]

    @periodo_final.setter
    def periodo_final(self, p: str) -> None:
        self.data[2] = p


class _FormulaRestricaoBase(Register):
    """
    Classe base para registros de fórmula de restrição elétrica LIBS.
    """

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def formula(self) -> Optional[str]:
        """
        A fórmula textual da restrição elétrica.

        :return: A fórmula.
        :rtype: str | None
        """
        return self.data[1]

    @formula.setter
    def formula(self, f: str) -> None:
        self.data[1] = f


class RestricaoEletricaLimitesFormulaPeriodoPatamar(_LimitesFormulaBase):
    """
    Registro `RESTRICAO-ELETRICA-LIMITES-FORMULA-PERIODO-PATAMAR`.
    """

    IDENTIFIER = "RESTRICAO-ELETRICA-LIMITES-FORMULA-PERIODO-PATAMAR"
    IDENTIFIER_DIGITS = 50
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            LiteralField(size=10),
            FloatField(size=24, decimal_digits=6, format="E"),
            FloatField(size=24, decimal_digits=6, format="E"),
        ],
        delimiter=";",
    )


class RestricaoEletricaHorizontePeriodo(_HorizontePeriodoBase):
    """
    Registro `RESTRICAO-ELETRICA-HORIZONTE-PERIODO`.
    """

    IDENTIFIER = "RESTRICAO-ELETRICA-HORIZONTE-PERIODO"
    IDENTIFIER_DIGITS = 36
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
        ],
        delimiter=";",
    )


class RestricaoEletricaInequacao(Register):
    """
    Registro `RESTRICAO-ELETRICA-INEQUACAO`.
    """

    IDENTIFIER = "RESTRICAO-ELETRICA-INEQUACAO"
    IDENTIFIER_DIGITS = 28
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=4),
            FloatField(size=24, decimal_digits=6, format="E"),
        ],
        delimiter=";",
    )

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def operador(self) -> Optional[str]:
        """
        O operador relacional (`<=`, `>=`, `=`).

        :return: O operador.
        :rtype: str | None
        """
        return self.data[1]

    @operador.setter
    def operador(self, op: str) -> None:
        self.data[1] = op

    @property
    def valor(self) -> Optional[float]:
        """
        O valor do lado direito da inequação.

        :return: O valor.
        :rtype: float | None
        """
        return self.data[2]

    @valor.setter
    def valor(self, v: float) -> None:
        self.data[2] = v


class RestricaoEletricaViolacao(Register):
    """
    Registro `RESTRICAO-ELETRICA-VIOLACAO`.
    """

    IDENTIFIER = "RESTRICAO-ELETRICA-VIOLACAO"
    IDENTIFIER_DIGITS = 27
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            FloatField(size=20, decimal_digits=2),
        ],
        delimiter=";",
    )

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código da restrição elétrica.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def tipo(self) -> Optional[str]:
        """
        O tipo de penalidade de violação.

        :return: O tipo.
        :rtype: str | None
        """
        return self.data[1]

    @tipo.setter
    def tipo(self, t: str) -> None:
        self.data[1] = t

    @property
    def custo(self) -> Optional[float]:
        """
        O custo unitário de violação.

        :return: O custo.
        :rtype: float | None
        """
        return self.data[2]

    @custo.setter
    def custo(self, c: float) -> None:
        self.data[2] = c


class RestricaoEletricaFormula(_FormulaRestricaoBase):
    """
    Registro `RESTRICAO-ELETRICA-FORMULA`.
    """

    IDENTIFIER = "RESTRICAO-ELETRICA-FORMULA"
    IDENTIFIER_DIGITS = 26
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=200),
        ],
        delimiter=";",
    )


class AliasEletricoValorPeriodoPatamar(Register):
    """
    Registro `ALIAS-ELETRICO-VALOR-PERIODO-PATAMAR`.
    """

    IDENTIFIER = "ALIAS-ELETRICO-VALOR-PERIODO-PATAMAR"
    IDENTIFIER_DIGITS = 36
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            LiteralField(size=10),
            FloatField(size=20, decimal_digits=4),
        ],
        delimiter=";",
    )

    @property
    def codigo_alias(self) -> Optional[int]:
        """
        O código do alias elétrico.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_alias.setter
    def codigo_alias(self, c: int) -> None:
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
    def patamar(self) -> Optional[str]:
        """
        O patamar de carga.

        :return: O patamar.
        :rtype: str | None
        """
        return self.data[3]

    @patamar.setter
    def patamar(self, p: str) -> None:
        self.data[3] = p

    @property
    def valor(self) -> Optional[float]:
        """
        O valor numérico do alias no período e patamar.

        :return: O valor.
        :rtype: float | None
        """
        return self.data[4]

    @valor.setter
    def valor(self, v: float) -> None:
        self.data[4] = v


class AliasEletrico(Register):
    """
    Registro `ALIAS-ELETRICO`.
    """

    IDENTIFIER = "ALIAS-ELETRICO"
    IDENTIFIER_DIGITS = 14
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=60),
        ],
        delimiter=";",
    )

    @property
    def codigo_alias(self) -> Optional[int]:
        """
        O código do alias elétrico.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_alias.setter
    def codigo_alias(self, c: int) -> None:
        self.data[0] = c

    @property
    def nome(self) -> Optional[str]:
        """
        O nome simbólico do alias.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @nome.setter
    def nome(self, n: str) -> None:
        self.data[1] = n


class ExpressaoEletrica(Register):
    """
    Registro `EXPRESSAO-ELETRICA`.
    """

    IDENTIFIER = "EXPRESSAO-ELETRICA"
    IDENTIFIER_DIGITS = 18
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=60),
            LiteralField(size=200),
        ],
        delimiter=";",
    )

    @property
    def codigo_expressao(self) -> Optional[int]:
        """
        O código da expressão elétrica.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_expressao.setter
    def codigo_expressao(self, c: int) -> None:
        self.data[0] = c

    @property
    def nome(self) -> Optional[str]:
        """
        O nome simbólico da expressão.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @nome.setter
    def nome(self, n: str) -> None:
        self.data[1] = n

    @property
    def formula(self) -> Optional[str]:
        """
        A fórmula textual da expressão.

        :return: A fórmula.
        :rtype: str | None
        """
        return self.data[2]

    @formula.setter
    def formula(self, f: str) -> None:
        self.data[2] = f


class ReLimFormPerPat(_LimitesFormulaBase):
    """
    Registro compacto `RE-LIM-FORM-PER-PAT`.
    """

    IDENTIFIER = "RE-LIM-FORM-PER-PAT"
    IDENTIFIER_DIGITS = 19
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            LiteralField(size=10),
            FloatField(size=24, decimal_digits=6, format="E"),
            FloatField(size=24, decimal_digits=6, format="E"),
        ],
        delimiter=";",
    )


class ReHorizPer(_HorizontePeriodoBase):
    """
    Registro compacto `RE-HORIZ-PER`.
    """

    IDENTIFIER = "RE-HORIZ-PER"
    IDENTIFIER_DIGITS = 12
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
        ],
        delimiter=";",
    )


class ReFormula(_FormulaRestricaoBase):
    """
    Registro compacto `RE`.
    """

    IDENTIFIER = "RE"
    IDENTIFIER_DIGITS = 2
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=200),
        ],
        delimiter=";",
    )
