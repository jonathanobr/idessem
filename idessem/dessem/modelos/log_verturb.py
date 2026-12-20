from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idessem.dessem.modelos.blocos.tabelacsv import TabelaCSV


class TabelaLogVerturb(TabelaCSV):
    """
    Bloco com as informações da tabela do arquivo `LOG_VERTURB`.
    """

    BEGIN_PATTERN = "------;------;"
    LINE_MODEL = Line(
        [
            IntegerField(size=6),
            IntegerField(size=6),
            LiteralField(size=20),
            FloatField(size=15, decimal_digits=4),
            LiteralField(size=10),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "codigo_usina",
        "nome_usina",
        "vertimento_turbinavel",
        "unidade",
    ]
    END_PATTERN = ""
