from cfinterface.components.register import Register
from cfinterface.components.line import Line
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.floatfield import FloatField
from cfinterface.components.literalfield import LiteralField

from typing import Optional


class HidreletricaCurvaJusante(Register):
    """ """

    __slots__ = []

    IDENTIFIER = "HIDRELETRICA-CURVAJUSANTE"
    IDENTIFIER_DIGITS = 26
    LINE = Line(
        [
            IntegerField(),
            IntegerField(),
            FloatField(decimal_digits=4),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica relacionada ao polinômio.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def indice_familia(self) -> Optional[int]:
        """
        O índice da família de polinômios.

        :return: O índice (sequencial).
        :rtype: int | None
        """
        return self.data[1]

    @indice_familia.setter
    def indice_familia(self, c: int) -> None:
        self.data[1] = c

    @property
    def nivel_montante_referencia(self) -> Optional[float]:
        """
        O nível de montante da usina de jusante
        de referência.

        :return: O nível em metros
        :rtype: float | None
        """
        return self.data[2]

    @nivel_montante_referencia.setter
    def nivel_montante_referencia(self, c: float) -> None:
        self.data[2] = c


class HidreletricaCurvaJusantePolinomioPorPartes(Register):
    """ """

    __slots__ = []

    IDENTIFIER = "HIDRELETRICA-CURVAJUSANTE-POLINOMIOPORPARTES"
    IDENTIFIER_DIGITS = 45
    LINE = Line(
        [
            IntegerField(),
            IntegerField(),
            IntegerField(),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica relacionada ao polinômio.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def indice_familia(self) -> Optional[int]:
        """
        O índice da família de polinômios.

        :return: O índice (sequencial).
        :rtype: int | None
        """
        return self.data[1]

    @indice_familia.setter
    def indice_familia(self, c: int) -> None:
        self.data[1] = c

    @property
    def numero_polinomios(self) -> Optional[int]:
        """
        O número de polinômios existentes na família.

        :return: O número de polinômios
        :rtype: int | None
        """
        return self.data[2]

    @numero_polinomios.setter
    def numero_polinomios(self, c: int) -> None:
        self.data[2] = c


class HidreletricaCurvaJusantePolinomioPorPartesSegmento(Register):
    """ """

    __slots__ = []

    IDENTIFIER = "HIDRELETRICA-CURVAJUSANTE-POLINOMIOPORPARTES-SEGMENTO"
    IDENTIFIER_DIGITS = 54
    LINE = Line(
        [
            IntegerField(),
            IntegerField(),
            IntegerField(),
            FloatField(size=20, decimal_digits=3),
            FloatField(size=20, decimal_digits=3),
            FloatField(size=20, decimal_digits=14, format="E"),
            FloatField(size=20, decimal_digits=14, format="E"),
            FloatField(size=20, decimal_digits=14, format="E"),
            FloatField(size=20, decimal_digits=14, format="E"),
            FloatField(size=20, decimal_digits=14, format="E"),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica relacionada ao polinômio.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def indice_familia(self) -> Optional[int]:
        """
        O índice da família de polinômios.

        :return: O índice (sequencial).
        :rtype: int | None
        """
        return self.data[1]

    @indice_familia.setter
    def indice_familia(self, c: int) -> None:
        self.data[1] = c

    @property
    def indice_polinomio(self) -> Optional[int]:
        """
        O índice do polinômio da respectiva família.

        :return: O índice do polinômio
        :rtype: int | None
        """
        return self.data[2]

    @indice_polinomio.setter
    def indice_polinomio(self, c: int) -> None:
        self.data[2] = c

    @property
    def limite_inferior_vazao_jusante(self) -> Optional[float]:
        """
        O limite inferior de vazão de jusante (defluência mais lateral)
        para janela de validade do polinômio.

        :return: O limite inferior de vazão de jusante
        :rtype: float | None
        """
        return self.data[3]

    @limite_inferior_vazao_jusante.setter
    def limite_inferior_vazao_jusante(self, c: float) -> None:
        self.data[3] = c

    @property
    def limite_superior_vazao_jusante(self) -> Optional[float]:
        """
        O limite superior de vazão de jusante (defluência mais lateral)
        para janela de validade do polinômio.

        :return: O limite superior de vazão de jusante
        :rtype: float | None
        """
        return self.data[4]

    @limite_superior_vazao_jusante.setter
    def limite_superior_vazao_jusante(self, c: float) -> None:
        self.data[4] = c

    @property
    def coeficiente_a0(self) -> Optional[float]:
        """
        O coeficiente de grau 0 do polinômio.

        :return: O coeficiente de grau 0 do polinômio
        :rtype: float | None
        """
        return self.data[5]

    @coeficiente_a0.setter
    def coeficiente_a0(self, c: float) -> None:
        self.data[5] = c

    @property
    def coeficiente_a1(self) -> Optional[float]:
        """
        O coeficiente de grau 1 do polinômio.

        :return: O coeficiente de grau 1 do polinômio
        :rtype: float | None
        """
        return self.data[6]

    @coeficiente_a1.setter
    def coeficiente_a1(self, c: float) -> None:
        self.data[6] = c

    @property
    def coeficiente_a2(self) -> Optional[float]:
        """
        O coeficiente de grau 2 do polinômio.

        :return: O coeficiente de grau 2 do polinômio
        :rtype: float | None
        """
        return self.data[7]

    @coeficiente_a2.setter
    def coeficiente_a2(self, c: float) -> None:
        self.data[7] = c

    @property
    def coeficiente_a3(self) -> Optional[float]:
        """
        O coeficiente de grau 3 do polinômio.

        :return: O coeficiente de grau 3 do polinômio
        :rtype: float | None
        """
        return self.data[8]

    @coeficiente_a3.setter
    def coeficiente_a3(self, c: float) -> None:
        self.data[8] = c

    @property
    def coeficiente_a4(self) -> Optional[float]:
        """
        O coeficiente de grau 4 do polinômio.

        :return: O coeficiente de grau 4 do polinômio
        :rtype: float | None
        """
        return self.data[9]

    @coeficiente_a4.setter
    def coeficiente_a4(self, c: float) -> None:
        self.data[9] = c


class HidreletricaCurvaJusanteAfogamentoExplicitoUsina(Register):
    """ """

    __slots__ = []

    IDENTIFIER = "HIDRELETRICA-CURVAJUSANTE-AFOGAMENTO-EXPLICITO-USINA"
    IDENTIFIER_DIGITS = 53
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=3),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica relacionada ao polinômio.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def considera_afogamento(self) -> Optional[str]:
        """
        Habilitação do afogamento explícito.

        :return: O flag da habilitação.
        :rtype: str | None
        """
        return self.data[1]

    @considera_afogamento.setter
    def considera_afogamento(self, c: str) -> None:
        self.data[1] = c


class HidreletricaCurvaJusanteAfogamentoExplicitoPadrao(Register):
    """ """

    __slots__ = []

    IDENTIFIER = "HIDRELETRICA-CURVAJUSANTE-AFOGAMENTO-EXPLICITO-PADRAO"
    IDENTIFIER_DIGITS = 54
    LINE = Line(
        [
            LiteralField(size=3),
        ],
        delimiter=";",
    )

    @property
    def considera_afogamento(self) -> Optional[str]:
        """
        Habilitação do afogamento explícito.

        :return: O flag da habilitação.
        :rtype: str | None
        """
        return self.data[0]

    @considera_afogamento.setter
    def considera_afogamento(self, c: str) -> None:
        self.data[0] = c


class HidreletricaVazaoJusanteInfluenciaDefluencia(Register):
    """ """

    IDENTIFIER = "HIDRELETRICA-VAZAO-JUSANTE-INFLUENCIA-DEFLUENCIA"
    IDENTIFIER_DIGITS = 48
    LINE = Line(
        [
            IntegerField(),
            FloatField(decimal_digits=3),
            FloatField(decimal_digits=3),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina_influenciada(self) -> Optional[int]:
        """
        O código da usina hidrelétrica influenciada.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_influenciada.setter
    def codigo_usina_influenciada(self, c: int) -> None:
        self.data[0] = c

    @property
    def fator_impacto_turbinamento(self) -> Optional[float]:
        """
        O fator de impacto referente ao turbinamento da usina.

        :return: O fator do turbinamento
        :rtype: float | None
        """
        return self.data[1]

    @fator_impacto_turbinamento.setter
    def fator_impacto_turbinamento(self, c: float) -> None:
        self.data[1] = c

    @property
    def fator_impacto_vertimento(self) -> Optional[float]:
        """
        O fator de impacto referente ao vertimento da usina.

        :return: O fator do vertimento
        :rtype: float | None
        """
        return self.data[2]

    @fator_impacto_vertimento.setter
    def fator_impacto_vertimento(self, c: float) -> None:
        self.data[2] = c


class HidreletricaVazaoJusanteInfluenciaPosto(Register):
    """ """

    IDENTIFIER = "HIDRELETRICA-VAZAO-JUSANTE-INFLUENCIA-POSTO"
    IDENTIFIER_DIGITS = 43
    LINE = Line(
        [
            IntegerField(),
            IntegerField(),
            FloatField(decimal_digits=3),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina_influenciada(self) -> Optional[int]:
        """
        O código da usina hidrelétrica influenciada.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_influenciada.setter
    def codigo_usina_influenciada(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_usina_influenciadora(self) -> Optional[float]:
        """
        O código da usina cuja vazão incremental influencia
        lateralmente.

        :return: O código da usina
        :rtype: float | None
        """
        return self.data[1]

    @codigo_usina_influenciadora.setter
    def codigo_usina_influenciadora(self, c: float) -> None:
        self.data[1] = c

    @property
    def fator_impacto(self) -> Optional[float]:
        """
        O fator de impacto referente a vazão lateral.

        :return: O fator da vazão lateral
        :rtype: float | None
        """
        return self.data[2]

    @fator_impacto.setter
    def fator_impacto(self, c: float) -> None:
        self.data[2] = c


class HidreletricaVazaoJusanteInfluenciaUsina(Register):
    """ """

    IDENTIFIER = "HIDRELETRICA-VAZAO-JUSANTE-INFLUENCIA-USINA"
    IDENTIFIER_DIGITS = 43
    LINE = Line(
        [
            IntegerField(),
            IntegerField(),
            FloatField(decimal_digits=3),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina_influenciada(self) -> Optional[int]:
        """
        O código da usina hidrelétrica influenciada.

        :return: O código da usina
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina_influenciada.setter
    def codigo_usina_influenciada(self, c: int) -> None:
        self.data[0] = c

    @property
    def codigo_usina_influenciadora(self) -> Optional[float]:
        """
        O código da usina cuja vazão defluente influencia
        lateralmente.

        :return: O código da usina
        :rtype: float | None
        """
        return self.data[1]

    @codigo_usina_influenciadora.setter
    def codigo_usina_influenciadora(self, c: float) -> None:
        self.data[1] = c

    @property
    def fator_impacto(self) -> Optional[float]:
        """
        O fator de impacto referente a vazão lateral.

        :return: O fator da vazão lateral
        :rtype: float | None
        """
        return self.data[2]

    @fator_impacto.setter
    def fator_impacto(self, c: float) -> None:
        self.data[2] = c


class HidreletricaPerdaHidraulicaGrade(Register):
    """
    Registro `HIDRELETRICA-PERDA-HIDRAULICA-GRADE` (grade 1D GAM).
    """

    IDENTIFIER = "HIDRELETRICA-PERDA-HIDRAULICA-GRADE"
    IDENTIFIER_DIGITS = 35
    LINE = Line(
        [
            IntegerField(),
            FloatField(size=16, decimal_digits=4),
            FloatField(size=16, decimal_digits=6),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica.

        :return: O código da usina.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def vazao_turbinada(self) -> Optional[float]:
        """
        A vazão turbinada na grade.

        :return: A vazão turbinada.
        :rtype: float | None
        """
        return self.data[1]

    @vazao_turbinada.setter
    def vazao_turbinada(self, q: float) -> None:
        self.data[1] = q

    @property
    def perda_hidraulica(self) -> Optional[float]:
        """
        A perda hidráulica correspondente.

        :return: A perda hidráulica.
        :rtype: float | None
        """
        return self.data[2]

    @perda_hidraulica.setter
    def perda_hidraulica(self, p: float) -> None:
        self.data[2] = p


class HidreletricaProdutibilidadeEspecificaGrade(Register):
    """
    Registro `HIDRELETRICA-PRODUTIBILIDADE-ESPECIFICA-GRADE` (grade 2D GAM).
    """

    IDENTIFIER = "HIDRELETRICA-PRODUTIBILIDADE-ESPECIFICA-GRADE"
    IDENTIFIER_DIGITS = 45
    LINE = Line(
        [
            IntegerField(),
            FloatField(size=16, decimal_digits=4),
            FloatField(size=16, decimal_digits=4),
            FloatField(size=16, decimal_digits=6),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica.

        :return: O código da usina.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def altura_queda_liquida(self) -> Optional[float]:
        """
        A altura de queda líquida na grade.

        :return: A altura de queda líquida.
        :rtype: float | None
        """
        return self.data[1]

    @altura_queda_liquida.setter
    def altura_queda_liquida(self, h: float) -> None:
        self.data[1] = h

    @property
    def vazao_turbinada(self) -> Optional[float]:
        """
        A vazão turbinada na grade.

        :return: A vazão turbinada.
        :rtype: float | None
        """
        return self.data[2]

    @vazao_turbinada.setter
    def vazao_turbinada(self, q: float) -> None:
        self.data[2] = q

    @property
    def produtibilidade_especifica(self) -> Optional[float]:
        """
        A produtibilidade específica correspondente.

        :return: A produtibilidade específica.
        :rtype: float | None
        """
        return self.data[3]

    @produtibilidade_especifica.setter
    def produtibilidade_especifica(self, r: float) -> None:
        self.data[3] = r


class HidreletricaFphad(Register):
    """
    Registro de plano secante `FPHAD` da LIBS.
    """

    IDENTIFIER = "FPHAD"
    IDENTIFIER_DIGITS = 5
    LINE = Line(
        [
            IntegerField(),
            FloatField(size=16, decimal_digits=6),
            FloatField(size=16, decimal_digits=6),
            FloatField(size=16, decimal_digits=6),
            FloatField(size=16, decimal_digits=6),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica.

        :return: O código da usina.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
        self.data[0] = c

    @property
    def coeficiente_turbinamento(self) -> Optional[float]:
        """
        O coeficiente associado à vazão turbinada.

        :return: O coeficiente.
        :rtype: float | None
        """
        return self.data[1]

    @coeficiente_turbinamento.setter
    def coeficiente_turbinamento(self, v: float) -> None:
        self.data[1] = v

    @property
    def coeficiente_volume(self) -> Optional[float]:
        """
        O coeficiente associado ao volume armazenado.

        :return: O coeficiente.
        :rtype: float | None
        """
        return self.data[2]

    @coeficiente_volume.setter
    def coeficiente_volume(self, v: float) -> None:
        self.data[2] = v

    @property
    def coeficiente_vertimento(self) -> Optional[float]:
        """
        O coeficiente associado ao vertimento.

        :return: O coeficiente.
        :rtype: float | None
        """
        return self.data[3]

    @coeficiente_vertimento.setter
    def coeficiente_vertimento(self, v: float) -> None:
        self.data[3] = v

    @property
    def termo_independente(self) -> Optional[float]:
        """
        O termo independente do plano secante.

        :return: O termo independente.
        :rtype: float | None
        """
        return self.data[4]

    @termo_independente.setter
    def termo_independente(self, v: float) -> None:
        self.data[4] = v


class VolumeReferencialTipoPadrao(Register):
    """
    Registro `VOLUME-REFERENCIAL-TIPO-PADRAO` de `volumes-referencia.csv`.
    """

    IDENTIFIER = "VOLUME-REFERENCIAL-TIPO-PADRAO"
    IDENTIFIER_DIGITS = 30
    LINE = Line([IntegerField()], delimiter=";")

    @property
    def tipo_padrao(self) -> Optional[int]:
        """
        O tipo padrão de volume referencial.

        :return: O tipo padrão.
        :rtype: int | None
        """
        return self.data[0]

    @tipo_padrao.setter
    def tipo_padrao(self, t: int) -> None:
        self.data[0] = t


class CadhVolRefPer(Register):
    """
    Registro `CADH-VOL-REF-PER` de `volumes-referencia.csv`.
    """

    IDENTIFIER = "CADH-VOL-REF-PER"
    IDENTIFIER_DIGITS = 16
    LINE = Line(
        [
            IntegerField(),
            LiteralField(size=20),
            LiteralField(size=20),
            FloatField(size=16, decimal_digits=2),
        ],
        delimiter=";",
    )

    @property
    def codigo_usina(self) -> Optional[int]:
        """
        O código da usina hidrelétrica.

        :return: O código da usina.
        :rtype: int | None
        """
        return self.data[0]

    @codigo_usina.setter
    def codigo_usina(self, c: int) -> None:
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
    def volume_referencia(self) -> Optional[float]:
        """
        O volume de referência em hm³.

        :return: O volume de referência.
        :rtype: float | None
        """
        return self.data[3]

    @volume_referencia.setter
    def volume_referencia(self, v: float) -> None:
        self.data[3] = v
