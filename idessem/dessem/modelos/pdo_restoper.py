from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idessem.dessem.modelos.blocos.tabelacsv import TabelaCSV


class TabelaPdoRestoper(TabelaCSV):
    """
    Bloco com as informações da tabela do arquivo `PDO_RESTOPER`.
    """

    BEGIN_PATTERN = "-------;---------;-----;"
    LINE_MODEL = Line(
        [
            LiteralField(size=8),
            LiteralField(size=10),
            IntegerField(size=6),
            LiteralField(size=8),
            IntegerField(size=8),
            LiteralField(size=20),
            LiteralField(size=6),
            LiteralField(size=6),
            LiteralField(size=6),
            IntegerField(size=8),
            FloatField(size=12, decimal_digits=4),
            LiteralField(size=6),
            FloatField(size=18, decimal_digits=4),
            FloatField(size=18, decimal_digits=2),
            FloatField(size=18, decimal_digits=4),
            FloatField(size=18, decimal_digits=2),
            FloatField(size=18, decimal_digits=5),
            LiteralField(size=55),
            LiteralField(size=20),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "tratamento",
        "status",
        "estagio",
        "nome_patamar",
        "codigo_usina",
        "nome_usina",
        "nome_submercado",
        "tipo_restricao",
        "codigo_tipo",
        "codigo_restricao",
        "fator",
        "aplicacao",
        "valor_elemento",
        "limite_inferior",
        "valor_restricao",
        "limite_superior",
        "multiplicador",
        "observacao",
        "justificativa",
    ]
    END_PATTERN = ""
