from typing import Optional, Union

from cfinterface.components.field import Field
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class _InfinitoFloatField(Field):
    """
    Campo numérico para `restseg.dat` que aceita valores em ponto fixo,
    em branco (`None`) e o marcador literal `"INFINITO"`.
    """

    def __init__(
        self,
        size: int = 10,
        starting_position: int = 0,
        decimal_digits: int = 2,
        value: Optional[Union[float, str]] = None,
    ) -> None:
        super().__init__(size, starting_position, value)
        self._decimal_digits = decimal_digits

    def _binary_read(self, line: bytes) -> Optional[Union[float, str]]:
        raise NotImplementedError("Binary files not supported for this field")

    def _textual_read(self, line: str) -> Optional[Union[float, str]]:
        raw = line[self._starting_position : self._ending_position].strip()
        if not raw:
            return None
        if raw.upper() == "INFINITO":
            return "INFINITO"
        return float(raw.replace(",", "."))

    def _binary_write(self) -> bytes:
        raise NotImplementedError("Binary files not supported for this field")

    def _textual_write(self) -> str:
        if self.value is None:
            return " " * self.size
        if isinstance(self.value, str):
            return self.value.strip().upper().rjust(self.size)
        return f"{self.value:.{self._decimal_digits}f}".rjust(self.size)

    @property
    def value(self) -> Optional[Union[float, str]]:
        return self._value

    @value.setter
    def value(self, val: Optional[Union[float, str]]) -> None:
        self._value = val


class TABSEGINDICE(Register):
    """
    Registro de índice de tabela de segurança (`TABSEG INDICE`).
    """

    IDENTIFIER = "TABSEG INDICE"
    IDENTIFIER_DIGITS = 13
    LINE = Line(
        [
            IntegerField(5, 14),
            LiteralField(100, 20),
        ]
    )

    @property
    def codigo_tabela(self) -> Optional[int]:
        """
        O código identificador da tabela.

        :return: O código da tabela.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_tabela.setter
    def codigo_tabela(self, c: int) -> None:
        self.data[0] = c

    @property
    def descricao(self) -> Optional[str]:
        """
        A descrição da tabela de segurança.

        :return: A descrição.
        :rtype: str | None
        """
        return self.data[1]

    @descricao.setter
    def descricao(self, d: str) -> None:
        self.data[1] = d


class TABSEGTABELA(Register):
    """
    Registro que associa variáveis/parâmetros a uma tabela (`TABSEG TABELA`).
    """

    IDENTIFIER = "TABSEG TABELA"
    IDENTIFIER_DIGITS = 13
    LINE = Line(
        [
            IntegerField(5, 14),
            LiteralField(6, 20),
            LiteralField(6, 27),
            LiteralField(5, 34),
            FloatField(5, 40, decimal_digits=2),
        ]
    )

    @property
    def codigo_tabela(self) -> Optional[int]:
        """
        O código identificador da tabela.

        :return: O código da tabela.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_tabela.setter
    def codigo_tabela(self, c: int) -> None:
        self.data[0] = c

    @property
    def tipo_variavel(self) -> Optional[str]:
        """
        O papel da variável (`CONTR` ou `PARAM`).

        :return: O tipo da variável.
        :rtype: str | None
        """
        return self.data[1]

    @tipo_variavel.setter
    def tipo_variavel(self, t: str) -> None:
        self.data[1] = t

    @property
    def tipo_entidade(self) -> Optional[str]:
        """
        O tipo da entidade (ex.: `RE`, `DREF`, `CARGA`).

        :return: O tipo da entidade.
        :rtype: str | None
        """
        return self.data[2]

    @tipo_entidade.setter
    def tipo_entidade(self, t: str) -> None:
        self.data[2] = t

    @property
    def identificador_entidade(self) -> Optional[str]:
        """
        O identificador da entidade.

        :return: O identificador.
        :rtype: str | None
        """
        return self.data[3]

    @identificador_entidade.setter
    def identificador_entidade(self, v: str) -> None:
        self.data[3] = v

    @property
    def percentual_carga(self) -> Optional[float]:
        """
        O percentual de carga opcional associado ao parâmetro.

        :return: O percentual de carga.
        :rtype: float | None
        """
        return self.data[4]

    @percentual_carga.setter
    def percentual_carga(self, p: float) -> None:
        self.data[4] = p


class TABSEGLIMITE(Register):
    """
    Registro de limites de discretização dos parâmetros (`TABSEG LIMITE`).
    """

    IDENTIFIER = "TABSEG LIMITE"
    IDENTIFIER_DIGITS = 13
    LINE = Line(
        [
            IntegerField(5, 14),
            _InfinitoFloatField(10, 20, 2),
            _InfinitoFloatField(10, 31, 2),
            _InfinitoFloatField(10, 42, 2),
        ]
    )

    @property
    def codigo_tabela(self) -> Optional[int]:
        """
        O código identificador da tabela.

        :return: O código da tabela.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_tabela.setter
    def codigo_tabela(self, c: int) -> None:
        self.data[0] = c

    @property
    def limite_parametro_1(self) -> Optional[Union[float, str]]:
        """
        O limite do parâmetro 1.

        :return: O limite.
        :rtype: float | str | None
        """
        return self.data[1]

    @limite_parametro_1.setter
    def limite_parametro_1(self, v: Union[float, str]) -> None:
        self.data[1] = v

    @property
    def limite_parametro_2(self) -> Optional[Union[float, str]]:
        """
        O limite do parâmetro 2.

        :return: O limite.
        :rtype: float | str | None
        """
        return self.data[2]

    @limite_parametro_2.setter
    def limite_parametro_2(self, v: Union[float, str]) -> None:
        self.data[2] = v

    @property
    def limite_parametro_3(self) -> Optional[Union[float, str]]:
        """
        O limite do parâmetro 3.

        :return: O limite.
        :rtype: float | str | None
        """
        return self.data[3]

    @limite_parametro_3.setter
    def limite_parametro_3(self, v: Union[float, str]) -> None:
        self.data[3] = v


class TABSEGCELULA(Register):
    """
    Registro de célula de uma tabela de segurança (`TABSEG CELULA`).
    """

    IDENTIFIER = "TABSEG CELULA"
    IDENTIFIER_DIGITS = 13
    LINE = Line(
        [
            IntegerField(5, 14),
            _InfinitoFloatField(10, 20, 2),
            LiteralField(1, 31),
            _InfinitoFloatField(10, 36, 2),
            _InfinitoFloatField(10, 48, 2),
            _InfinitoFloatField(10, 60, 2),
            _InfinitoFloatField(10, 72, 2),
            _InfinitoFloatField(10, 84, 2),
            _InfinitoFloatField(10, 96, 2),
        ]
    )

    @property
    def codigo_tabela(self) -> Optional[int]:
        """
        O código identificador da tabela.

        :return: O código da tabela.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_tabela.setter
    def codigo_tabela(self, c: int) -> None:
        self.data[0] = c

    @property
    def limite(self) -> Optional[Union[float, str]]:
        """
        O valor do limite aplicável à célula.

        :return: O limite.
        :rtype: float | str | None
        """
        return self.data[1]

    @limite.setter
    def limite(self, v: Union[float, str]) -> None:
        self.data[1] = v

    @property
    def flag_percentual(self) -> Optional[str]:
        """
        O flag percentual da célula (`S`, `N`, `F` ou vazio).

        :return: O flag.
        :rtype: str | None
        """
        return self.data[2]

    @flag_percentual.setter
    def flag_percentual(self, f: str) -> None:
        self.data[2] = f

    @property
    def parametro_1_inferior(self) -> Optional[Union[float, str]]:
        """
        O limite inferior do parâmetro 1.

        :return: O valor inferior.
        :rtype: float | str | None
        """
        return self.data[3]

    @parametro_1_inferior.setter
    def parametro_1_inferior(self, v: Union[float, str]) -> None:
        self.data[3] = v

    @property
    def parametro_1_superior(self) -> Optional[Union[float, str]]:
        """
        O limite superior do parâmetro 1.

        :return: O valor superior.
        :rtype: float | str | None
        """
        return self.data[4]

    @parametro_1_superior.setter
    def parametro_1_superior(self, v: Union[float, str]) -> None:
        self.data[4] = v

    @property
    def parametro_2_inferior(self) -> Optional[Union[float, str]]:
        """
        O limite inferior do parâmetro 2.

        :return: O valor inferior.
        :rtype: float | str | None
        """
        return self.data[5]

    @parametro_2_inferior.setter
    def parametro_2_inferior(self, v: Union[float, str]) -> None:
        self.data[5] = v

    @property
    def parametro_2_superior(self) -> Optional[Union[float, str]]:
        """
        O limite superior do parâmetro 2.

        :return: O valor superior.
        :rtype: float | str | None
        """
        return self.data[6]

    @parametro_2_superior.setter
    def parametro_2_superior(self, v: Union[float, str]) -> None:
        self.data[6] = v

    @property
    def parametro_3_inferior(self) -> Optional[Union[float, str]]:
        """
        O limite inferior do parâmetro 3.

        :return: O valor inferior.
        :rtype: float | str | None
        """
        return self.data[7]

    @parametro_3_inferior.setter
    def parametro_3_inferior(self, v: Union[float, str]) -> None:
        self.data[7] = v

    @property
    def parametro_3_superior(self) -> Optional[Union[float, str]]:
        """
        O limite superior do parâmetro 3.

        :return: O valor superior.
        :rtype: float | str | None
        """
        return self.data[8]

    @parametro_3_superior.setter
    def parametro_3_superior(self, v: Union[float, str]) -> None:
        self.data[8] = v
