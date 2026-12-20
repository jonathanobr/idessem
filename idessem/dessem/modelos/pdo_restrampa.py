from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idessem.dessem.modelos.blocos.tabelacsv import TabelaCSV


class TabelaPdoRestrampa(TabelaCSV):
    """
    Bloco com as informações da tabela do arquivo `PDO_RESTRAMPA`.
    """

    BEGIN_PATTERN = "--;-----;-------;"
    LINE_MODEL = Line(
        [
            LiteralField(size=4),
            IntegerField(size=6),
            IntegerField(size=8),
            IntegerField(size=8),
            LiteralField(size=20),
            LiteralField(size=20),
            LiteralField(size=8),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "violacao",
        "estagio",
        "codigo_restricao",
        "codigo_usina",
        "nome_usina",
        "variavel_rampa",
        "unidade",
        "valor_atual",
        "valor_anterior",
        "variacao",
        "rampa_inferior",
        "rampa_superior",
        "multiplicador",
    ]
    END_PATTERN = ""
