from typing import Optional, Union

from cfinterface.components.field import Field
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.register import Register


class _StageDayField(Field):
    """
    Campo para dias de estágio em registros delimitados por `;`, preservando
    marcadores especiais como `I` (início) e `F` (fim) além de inteiros.
    """

    def __init__(
        self,
        size: int = 2,
        starting_position: int = 0,
        special_day_character: str = "F",
        value: Optional[Union[int, str]] = None,
    ) -> None:
        super().__init__(size, starting_position, value)
        self._special_day_character = special_day_character.upper()

    def _binary_read(self, line: bytes) -> Optional[Union[int, str]]:
        raise NotImplementedError("Binary files not supported for this field")

    def _textual_read(self, line: str) -> Optional[Union[int, str]]:
        raw = line[self._starting_position : self._ending_position].strip()
        if not raw:
            return None
        if raw.upper() == self._special_day_character:
            return self._special_day_character
        return int(raw)

    def _binary_write(self) -> bytes:
        raise NotImplementedError("Binary files not supported for this field")

    def _textual_write(self) -> str:
        if self.value is None:
            return " " * self.size
        return str(self.value).rjust(self.size)

    @property
    def value(self) -> Optional[Union[int, str]]:
        return self._value

    @value.setter
    def value(self, val: Optional[Union[int, str]]) -> None:
        self._value = val


class _CadastroFonteRenovavel(Register):
    """
    Classe base para registros de cadastro de fontes renováveis
    (`EOLICA` e `SOLAR`).
    """

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código de identificação da usina em questão
        no modelo.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def nome_usina(self) -> Optional[str]:
        """
        O nome da usina em questão.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @nome_usina.setter
    def nome_usina(self, n: str) -> None:
        self.data[1] = n

    @property
    def potencia_maxima(self) -> Optional[float]:
        """
        A potência máxima de geração da usina.

        :return: A potência máxima.
        :rtype: float | None
        """
        return self.data[2]

    @potencia_maxima.setter
    def potencia_maxima(self, p: float) -> None:
        self.data[2] = p

    @property
    def fator_capacidade(self) -> Optional[float]:
        """
        O fator de capacidade da usina.

        :return: O fator de capacidade.
        :rtype: float | None
        """
        return self.data[3]

    @fator_capacidade.setter
    def fator_capacidade(self, p: float) -> None:
        self.data[3] = p

    @property
    def constrained_off(self) -> Optional[int]:
        """
        A consideração ou não de constrained-off para
        a usina.

        :return: O valor do flag.
        :rtype: int | None
        """
        return self.data[4]

    @constrained_off.setter
    def constrained_off(self, p: int) -> None:
        self.data[4] = p


class _BarraFonteRenovavel(Register):
    """
    Classe base para registros de relação entre fonte renovável e barra
    (`EOLICABARRA` e `SOLARBARRA`).
    """

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código de identificação da usina que se conecta
        à barra.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def codigo_barra(self) -> Optional[int]:
        """
        O código de identificação da barra à qual a usina
        se conecta.

        :return: O código.
        :rtype: int | None
        """
        return self.data[1]

    @codigo_barra.setter
    def codigo_barra(self, n: int) -> None:
        self.data[1] = n


class _SubmercadoFonteRenovavel(Register):
    """
    Classe base para registros de relação entre fonte renovável e submercado
    (`EOLICASUBM` e `SOLARSUBM`).
    """

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código de identificação da usina que pertence ao submercado.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def submercado(self) -> Optional[str]:
        """
        O nome do submercado à qual a usina pertence.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @submercado.setter
    def submercado(self, n: str) -> None:
        self.data[1] = n


class _GeracaoFonteRenovavel(Register):
    """
    Classe base para registros de geração prevista de fontes renováveis
    (`EOLICA-GERACAO` e `SOLAR-GERACAO`).
    """

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código de identificação da usina.

        :return: O código.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def dia_inicio(self) -> Optional[Union[int, str]]:
        """
        O dia de início da validade do valor de geração.

        :return: O dia (inteiro ou marcador `"I"`).
        :rtype: int | str | None
        """
        return self.data[1]

    @dia_inicio.setter
    def dia_inicio(self, n: Union[int, str]) -> None:
        self.data[1] = n

    @property
    def hora_inicio(self) -> Optional[int]:
        """
        A hora de início da validade do valor de geração.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[2]

    @hora_inicio.setter
    def hora_inicio(self, n: int) -> None:
        self.data[2] = n

    @property
    def meia_hora_inicio(self) -> Optional[int]:
        """
        O flag indicando a meia-hora de início da
        validade do valor de geração.

        :return: O valor do flag.
        :rtype: int | None
        """
        return self.data[3]

    @meia_hora_inicio.setter
    def meia_hora_inicio(self, n: int) -> None:
        self.data[3] = n

    @property
    def dia_fim(self) -> Optional[Union[int, str]]:
        """
        O dia de fim da validade do valor de geração.

        :return: O dia (inteiro ou marcador `"F"`).
        :rtype: int | str | None
        """
        return self.data[4]

    @dia_fim.setter
    def dia_fim(self, n: Union[int, str]) -> None:
        self.data[4] = n

    @property
    def hora_fim(self) -> Optional[int]:
        """
        A hora de fim da validade do valor de geração.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[5]

    @hora_fim.setter
    def hora_fim(self, n: int) -> None:
        self.data[5] = n

    @property
    def meia_hora_fim(self) -> Optional[int]:
        """
        O flag indicando a meia-hora de fim da
        validade do valor de geração.

        :return: O valor do flag.
        :rtype: int | None
        """
        return self.data[6]

    @meia_hora_fim.setter
    def meia_hora_fim(self, n: int) -> None:
        self.data[6] = n

    @property
    def geracao(self) -> Optional[float]:
        """
        O valor de geração válido para o intervalo
        definido.

        :return: O valor da geração.
        :rtype: float | None
        """
        return self.data[7]

    @geracao.setter
    def geracao(self, n: float) -> None:
        self.data[7] = n


class EOLICA(_CadastroFonteRenovavel):
    """
    Registro que contém o cadastro de uma fonte de geração
    não simulada.
    """

    IDENTIFIER = "EOLICA"
    IDENTIFIER_DIGITS = 6
    LINE = Line(
        [
            IntegerField(5, 0),
            LiteralField(40, 0),
            FloatField(10, 0, decimal_digits=0),
            FloatField(10, 0, decimal_digits=0),
            IntegerField(1, 0),
        ],
        delimiter=";",
    )


class EOLICABARRA(_BarraFonteRenovavel):
    """
    Registro que contém o cadastro de uma relação entre uma
    usina e uma barra.
    """

    IDENTIFIER = "EOLICABARRA"
    IDENTIFIER_DIGITS = 11
    LINE = Line(
        [
            IntegerField(5, 0),
            IntegerField(5, 0),
        ],
        delimiter=";",
    )


class EOLICASUBM(_SubmercadoFonteRenovavel):
    """
    Registro que contém o cadastro de uma relação entre uma
    usina e um submercado à qual a usina pertence.
    """

    IDENTIFIER = "EOLICASUBM"
    IDENTIFIER_DIGITS = 10
    LINE = Line(
        [
            IntegerField(5, 0),
            LiteralField(2, 0),
        ],
        delimiter=";",
    )


class EOLICAGERACAO(_GeracaoFonteRenovavel):
    """
    Registro que contém os valores das gerações disponíveis
    previstas das usinas.
    """

    IDENTIFIER = "EOLICA-GERACAO"
    IDENTIFIER_DIGITS = 14
    LINE = Line(
        [
            IntegerField(5, 0),
            _StageDayField(2, 0, "I"),
            IntegerField(2, 0),
            IntegerField(1, 0),
            _StageDayField(2, 0, "F"),
            IntegerField(2, 0),
            IntegerField(1, 0),
            FloatField(10, 0, decimal_digits=2),
        ],
        delimiter=";",
    )


class SOLAR(_CadastroFonteRenovavel):
    """
    Registro que contém o cadastro de uma usina solar fotovoltaica.
    """

    IDENTIFIER = "SOLAR"
    IDENTIFIER_DIGITS = 5
    LINE = Line(
        [
            IntegerField(5, 0),
            LiteralField(40, 0),
            FloatField(10, 0, decimal_digits=2),
            FloatField(10, 0, decimal_digits=2),
            IntegerField(1, 0),
        ],
        delimiter=";",
    )


class SOLARBARRA(_BarraFonteRenovavel):
    """
    Registro que contém o cadastro de uma relação entre uma
    usina solar e uma barra.
    """

    IDENTIFIER = "SOLARBARRA"
    IDENTIFIER_DIGITS = 10
    LINE = Line(
        [
            IntegerField(5, 0),
            IntegerField(5, 0),
        ],
        delimiter=";",
    )


class SOLARSUBM(_SubmercadoFonteRenovavel):
    """
    Registro que contém o cadastro de uma relação entre uma
    usina solar e um submercado.
    """

    IDENTIFIER = "SOLARSUBM"
    IDENTIFIER_DIGITS = 9
    LINE = Line(
        [
            IntegerField(5, 0),
            LiteralField(2, 0),
        ],
        delimiter=";",
    )


class SOLARGERACAO(_GeracaoFonteRenovavel):
    """
    Registro que contém os valores das gerações disponíveis
    previstas das usinas solares.
    """

    IDENTIFIER = "SOLAR-GERACAO"
    IDENTIFIER_DIGITS = 13
    LINE = Line(
        [
            IntegerField(5, 0),
            _StageDayField(2, 0, "I"),
            IntegerField(2, 0),
            IntegerField(1, 0),
            _StageDayField(2, 0, "F"),
            IntegerField(2, 0),
            IntegerField(1, 0),
            FloatField(10, 0, decimal_digits=2),
        ],
        delimiter=";",
    )


class ARMAZENAMENTOCAD(Register):
    """
    Registro que contém o cadastro de uma unidade de armazenamento
    em bateria (`ARMAZENAMENTO-CAD`).
    """

    IDENTIFIER = "ARMAZENAMENTO-CAD"
    IDENTIFIER_DIGITS = 17
    LINE = Line(
        [
            IntegerField(5, 0),
            LiteralField(40, 0),
            FloatField(10, 0, decimal_digits=2),
            FloatField(10, 0, decimal_digits=2),
            FloatField(10, 0, decimal_digits=2),
            FloatField(10, 0, decimal_digits=2),
            IntegerField(5, 0),
            LiteralField(2, 0),
        ],
        delimiter=";",
    )

    @property
    def codigo_bateria(self) -> Optional[int]:
        """
        O código identificador da unidade de armazenamento.

        :return: O código da bateria.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_bateria.setter
    def codigo_bateria(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def nome_bateria(self) -> Optional[str]:
        """
        O nome da unidade de armazenamento.

        :return: O nome.
        :rtype: str | None
        """
        return self.data[1]

    @nome_bateria.setter
    def nome_bateria(self, nome: str) -> None:
        self.data[1] = nome

    @property
    def capacidade_armazenamento(self) -> Optional[float]:
        """
        A capacidade de armazenamento de energia (MWh).

        :return: A capacidade.
        :rtype: float | None
        """
        return self.data[2]

    @capacidade_armazenamento.setter
    def capacidade_armazenamento(self, c: float) -> None:
        self.data[2] = c

    @property
    def potencia_carga(self) -> Optional[float]:
        """
        A potência máxima de carga (MW).

        :return: A potência de carga.
        :rtype: float | None
        """
        return self.data[3]

    @potencia_carga.setter
    def potencia_carga(self, p: float) -> None:
        self.data[3] = p

    @property
    def potencia_descarga(self) -> Optional[float]:
        """
        A potência máxima de descarga (MW).

        :return: A potência de descarga.
        :rtype: float | None
        """
        return self.data[4]

    @potencia_descarga.setter
    def potencia_descarga(self, p: float) -> None:
        self.data[4] = p

    @property
    def eficiencia_descarga(self) -> Optional[float]:
        """
        A eficiência de descarga da unidade de armazenamento.

        :return: A eficiência de descarga.
        :rtype: float | None
        """
        return self.data[5]

    @eficiencia_descarga.setter
    def eficiencia_descarga(self, e: float) -> None:
        self.data[5] = e

    @property
    def codigo_barra(self) -> Optional[int]:
        """
        O código da barra à qual a unidade se conecta.

        :return: O código da barra.
        :rtype: int | None
        """
        return self.data[6]

    @codigo_barra.setter
    def codigo_barra(self, b: int) -> None:
        self.data[6] = b

    @property
    def submercado(self) -> Optional[str]:
        """
        A sigla do submercado da unidade de armazenamento.

        :return: O submercado.
        :rtype: str | None
        """
        return self.data[7]

    @submercado.setter
    def submercado(self, s: str) -> None:
        self.data[7] = s


class ARMAZENAMENTOINIC(Register):
    """
    Registro que define o estado de carga inicial de uma unidade de
    armazenamento (`ARMAZENAMENTO-INIC`).
    """

    IDENTIFIER = "ARMAZENAMENTO-INIC"
    IDENTIFIER_DIGITS = 18
    LINE = Line(
        [
            IntegerField(5, 0),
            FloatField(10, 0, decimal_digits=2),
        ],
        delimiter=";",
    )

    @property
    def codigo_bateria(self) -> Optional[int]:
        """
        O código identificador da unidade de armazenamento.

        :return: O código da bateria.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_bateria.setter
    def codigo_bateria(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def estado_carga_inicial(self) -> Optional[float]:
        """
        O estado de carga inicial da unidade de armazenamento.

        :return: O estado de carga inicial.
        :rtype: float | None
        """
        return self.data[1]

    @estado_carga_inicial.setter
    def estado_carga_inicial(self, e: float) -> None:
        self.data[1] = e


class ARMAZENAMENTOLIMITES(Register):
    """
    Registro que define os limites operativos de uma unidade de
    armazenamento (`ARMAZENAMENTO-LIMITES`).
    """

    IDENTIFIER = "ARMAZENAMENTO-LIMITES"
    IDENTIFIER_DIGITS = 21
    LINE = Line(
        [
            IntegerField(5, 0),
            IntegerField(2, 0),
            _StageDayField(2, 0, "I"),
            IntegerField(2, 0),
            IntegerField(1, 0),
            _StageDayField(2, 0, "F"),
            IntegerField(2, 0),
            IntegerField(1, 0),
            FloatField(10, 0, decimal_digits=2),
            FloatField(10, 0, decimal_digits=2),
        ],
        delimiter=";",
    )

    @property
    def codigo_bateria(self) -> Optional[int]:
        """
        O código identificador da unidade de armazenamento.

        :return: O código da bateria.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_bateria.setter
    def codigo_bateria(self, cod: int) -> None:
        self.data[0] = cod

    @property
    def tipo_limite(self) -> Optional[int]:
        """
        O tipo do limite operativo da bateria.

        :return: O tipo de limite.
        :rtype: int | None
        """
        return self.data[1]

    @tipo_limite.setter
    def tipo_limite(self, t: int) -> None:
        self.data[1] = t

    @property
    def dia_inicio(self) -> Optional[Union[int, str]]:
        """
        O dia inicial de validade do limite.

        :return: O dia (inteiro ou marcador `"I"`).
        :rtype: int | str | None
        """
        return self.data[2]

    @dia_inicio.setter
    def dia_inicio(self, n: Union[int, str]) -> None:
        self.data[2] = n

    @property
    def hora_inicio(self) -> Optional[int]:
        """
        A hora inicial de validade do limite.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[3]

    @hora_inicio.setter
    def hora_inicio(self, n: int) -> None:
        self.data[3] = n

    @property
    def meia_hora_inicio(self) -> Optional[int]:
        """
        A meia-hora inicial de validade do limite.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[4]

    @meia_hora_inicio.setter
    def meia_hora_inicio(self, n: int) -> None:
        self.data[4] = n

    @property
    def dia_fim(self) -> Optional[Union[int, str]]:
        """
        O dia final de validade do limite.

        :return: O dia (inteiro ou marcador `"F"`).
        :rtype: int | str | None
        """
        return self.data[5]

    @dia_fim.setter
    def dia_fim(self, n: Union[int, str]) -> None:
        self.data[5] = n

    @property
    def hora_fim(self) -> Optional[int]:
        """
        A hora final de validade do limite.

        :return: A hora.
        :rtype: int | None
        """
        return self.data[6]

    @hora_fim.setter
    def hora_fim(self, n: int) -> None:
        self.data[6] = n

    @property
    def meia_hora_fim(self) -> Optional[int]:
        """
        A meia-hora final de validade do limite.

        :return: A meia-hora.
        :rtype: int | None
        """
        return self.data[7]

    @meia_hora_fim.setter
    def meia_hora_fim(self, n: int) -> None:
        self.data[7] = n

    @property
    def limite_inferior(self) -> Optional[float]:
        """
        O limite inferior da grandeza operativa.

        :return: O limite inferior.
        :rtype: float | None
        """
        return self.data[8]

    @limite_inferior.setter
    def limite_inferior(self, lim: float) -> None:
        self.data[8] = lim

    @property
    def limite_superior(self) -> Optional[float]:
        """
        O limite superior da grandeza operativa.

        :return: O limite superior.
        :rtype: float | None
        """
        return self.data[9]

    @limite_superior.setter
    def limite_superior(self, lim: float) -> None:
        self.data[9] = lim
