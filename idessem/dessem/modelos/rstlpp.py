from typing import Optional

from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class _RegistroRestricaoLpp(Register):
    """
    Classe base para registros `RSTSEG` e `ADICRS` de `rstlpp.dat`.
    """

    @property
    def mnemonico_grupo(self) -> Optional[str]:
        """
        O mnemônico do grupo da restrição.

        :return: O mnemônico do grupo.
        :rtype: str | None
        """
        return self.data[0]

    @mnemonico_grupo.setter
    def mnemonico_grupo(self, v: str) -> None:
        self.data[0] = v

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código numérico da restrição LPP.

        :return: O código da restrição.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[1] = c

    @property
    def flag_tipo(self) -> Optional[int]:
        """
        O flag opcional presente entre código da restrição e `DREF`
        em versões mais antigas.

        :return: O flag, se presente.
        :rtype: int | None
        """
        return self.data[2]

    @flag_tipo.setter
    def flag_tipo(self, f: int) -> None:
        self.data[2] = f

    @property
    def codigo_dref(self) -> Optional[int]:
        """
        O código do somatório de fluxo (`DREF`).

        :return: O código `DREF`.
        :rtype: int | None
        """
        return self.data[3]

    @codigo_dref.setter
    def codigo_dref(self, c: int) -> None:
        self.data[3] = c

    @property
    def chave(self) -> Optional[str]:
        """
        A chave do elemento controlador (ex.: `RELE`, `DREF`, `CARGA`).

        :return: A chave.
        :rtype: str | None
        """
        return self.data[4]

    @chave.setter
    def chave(self, v: str) -> None:
        self.data[4] = v

    @property
    def identificador(self) -> Optional[str]:
        """
        O identificador do elemento controlador.

        :return: O identificador.
        :rtype: str | None
        """
        return self.data[5]

    @identificador.setter
    def identificador(self, v: str) -> None:
        self.data[5] = v

    @property
    def descricao(self) -> Optional[str]:
        """
        A descrição textual da restrição.

        :return: A descrição.
        :rtype: str | None
        """
        return self.data[6]

    @descricao.setter
    def descricao(self, v: str) -> None:
        self.data[6] = v


class RSTSEG(_RegistroRestricaoLpp):
    """
    Registro que define uma restrição linear por partes (`RSTSEG`).
    """

    IDENTIFIER = "RSTSEG"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            LiteralField(7, 7),
            IntegerField(4, 15),
            IntegerField(1, 19),
            IntegerField(4, 20),
            LiteralField(5, 25),
            LiteralField(5, 31),
            LiteralField(40, 37),
        ]
    )


class ADICRS(_RegistroRestricaoLpp):
    """
    Registro que adiciona termos à restrição linear por partes (`ADICRS`).
    """

    IDENTIFIER = "ADICRS"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            LiteralField(7, 7),
            IntegerField(4, 15),
            IntegerField(1, 19),
            IntegerField(4, 20),
            LiteralField(5, 25),
            LiteralField(5, 31),
            LiteralField(40, 37),
        ]
    )


class PARAM(Register):
    """
    Registro que define o parâmetro de uma restrição LPP (`PARAM`).
    """

    IDENTIFIER = "PARAM"
    IDENTIFIER_DIGITS = 5
    LINE = Line(
        [
            IntegerField(4, 6),
            LiteralField(5, 11),
            LiteralField(5, 17),
        ]
    )

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código numérico da restrição LPP.

        :return: O código da restrição.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def tipo_parametro(self) -> Optional[str]:
        """
        O tipo do parâmetro (ex.: `CARGA`).

        :return: O tipo.
        :rtype: str | None
        """
        return self.data[1]

    @tipo_parametro.setter
    def tipo_parametro(self, t: str) -> None:
        self.data[1] = t

    @property
    def identificador_parametro(self) -> Optional[str]:
        """
        O identificador do parâmetro (ex.: `NE`, `SIN`).

        :return: O identificador.
        :rtype: str | None
        """
        return self.data[2]

    @identificador_parametro.setter
    def identificador_parametro(self, v: str) -> None:
        self.data[2] = v


class VPARM(Register):
    """
    Registro que define as faixas de validade do parâmetro (`VPARM`).
    """

    IDENTIFIER = "VPARM"
    IDENTIFIER_DIGITS = 5
    LINE = Line(
        [
            IntegerField(4, 6),
            IntegerField(2, 11),
            FloatField(10, 14, decimal_digits=2),
            FloatField(10, 25, decimal_digits=2),
            FloatField(10, 36, decimal_digits=2),
            FloatField(10, 47, decimal_digits=2),
        ]
    )

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código numérico da restrição LPP.

        :return: O código da restrição.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def indice_faixa(self) -> Optional[int]:
        """
        O índice da faixa do parâmetro.

        :return: O índice da faixa.
        :rtype: int | None
        """
        return self.data[1]

    @indice_faixa.setter
    def indice_faixa(self, p: int) -> None:
        self.data[1] = p

    @property
    def limite_inferior_1(self) -> Optional[float]:
        """
        O limite inferior da primeira dimensão.

        :return: O limite inferior.
        :rtype: float | None
        """
        return self.data[2]

    @limite_inferior_1.setter
    def limite_inferior_1(self, v: float) -> None:
        self.data[2] = v

    @property
    def limite_superior_1(self) -> Optional[float]:
        """
        O limite superior da primeira dimensão.

        :return: O limite superior.
        :rtype: float | None
        """
        return self.data[3]

    @limite_superior_1.setter
    def limite_superior_1(self, v: float) -> None:
        self.data[3] = v

    @property
    def limite_inferior_2(self) -> Optional[float]:
        """
        O limite inferior da segunda dimensão.

        :return: O limite inferior.
        :rtype: float | None
        """
        return self.data[4]

    @limite_inferior_2.setter
    def limite_inferior_2(self, v: float) -> None:
        self.data[4] = v

    @property
    def limite_superior_2(self) -> Optional[float]:
        """
        O limite superior da segunda dimensão.

        :return: O limite superior.
        :rtype: float | None
        """
        return self.data[5]

    @limite_superior_2.setter
    def limite_superior_2(self, v: float) -> None:
        self.data[5] = v


class RESLPP(Register):
    """
    Registro que define um hiperplano da restrição LPP (`RESLPP`).
    """

    IDENTIFIER = "RESLPP"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            IntegerField(4, 7),
            IntegerField(2, 11),
            IntegerField(2, 13),
            FloatField(10, 16, decimal_digits=4),
            FloatField(10, 27, decimal_digits=2),
            FloatField(10, 38, decimal_digits=4),
            FloatField(10, 49, decimal_digits=4),
            FloatField(10, 60, decimal_digits=4),
        ]
    )

    @property
    def codigo_restricao(self) -> Optional[int]:
        """
        O código numérico da restrição LPP.

        :return: O código da restrição.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_restricao.setter
    def codigo_restricao(self, c: int) -> None:
        self.data[0] = c

    @property
    def indice_faixa(self) -> Optional[int]:
        """
        O índice da faixa (`P`).

        :return: O índice da faixa.
        :rtype: int | None
        """
        return self.data[1]

    @indice_faixa.setter
    def indice_faixa(self, p: int) -> None:
        self.data[1] = p

    @property
    def indice_corte(self) -> Optional[int]:
        """
        O índice do corte (`I`).

        :return: O índice do corte.
        :rtype: int | None
        """
        return self.data[2]

    @indice_corte.setter
    def indice_corte(self, i: int) -> None:
        self.data[2] = i

    @property
    def coeficiente_angular(self) -> Optional[float]:
        """
        O coeficiente angular da reta.

        :return: O coeficiente angular.
        :rtype: float | None
        """
        return self.data[3]

    @coeficiente_angular.setter
    def coeficiente_angular(self, v: float) -> None:
        self.data[3] = v

    @property
    def coeficiente_linear(self) -> Optional[float]:
        """
        O coeficiente linear da reta.

        :return: O coeficiente linear.
        :rtype: float | None
        """
        return self.data[4]

    @coeficiente_linear.setter
    def coeficiente_linear(self, v: float) -> None:
        self.data[4] = v

    @property
    def coeficiente_adicional_1(self) -> Optional[float]:
        """
        O primeiro coeficiente adicional de controle.

        :return: O coeficiente adicional 1.
        :rtype: float | None
        """
        return self.data[5]

    @coeficiente_adicional_1.setter
    def coeficiente_adicional_1(self, v: float) -> None:
        self.data[5] = v

    @property
    def coeficiente_adicional_2(self) -> Optional[float]:
        """
        O segundo coeficiente adicional de controle.

        :return: O coeficiente adicional 2.
        :rtype: float | None
        """
        return self.data[6]

    @coeficiente_adicional_2.setter
    def coeficiente_adicional_2(self, v: float) -> None:
        self.data[6] = v

    @property
    def coeficiente_adicional_3(self) -> Optional[float]:
        """
        O terceiro coeficiente adicional de controle.

        :return: O coeficiente adicional 3.
        :rtype: float | None
        """
        return self.data[7]

    @coeficiente_adicional_3.setter
    def coeficiente_adicional_3(self, v: float) -> None:
        self.data[7] = v
