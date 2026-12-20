from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idessem.dessem.modelos.blocos.tabelacsv import TabelaCSV


class TabelaPdoOperRsttab(TabelaCSV):
    """
    Bloco com as informações da tabela do arquivo `PDO_OPER_RSTTAB`.
    """

    BEGIN_PATTERN = (
        "-----;-------;----------------------------------------------------;"
    )
    LINE_MODEL = Line(
        [
            IntegerField(size=6),
            IntegerField(size=8),
            LiteralField(size=60),
            IntegerField(size=8),
            IntegerField(size=10),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
            LiteralField(size=10),
            LiteralField(size=8),
            FloatField(size=14, decimal_digits=2),
            FloatField(size=24, decimal_digits=8),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "codigo_restricao",
        "nome_restricao",
        "codigo_dref",
        "codigo_re",
        "somatorio_fluxo",
        "limite_tabela",
        "limite_utilizado",
        "tipo_parametro",
        "codigo_parametro",
        "valor_parametro",
        "multiplicador",
    ]
    END_PATTERN = ""
