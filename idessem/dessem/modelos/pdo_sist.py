from typing import IO, Any

from cfinterface.components.integerfield import IntegerField
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.floatfield import FloatField
from cfinterface.components.line import Line
from idessem.dessem.modelos.blocos.tabelacsv import TabelaCSV


class _TabelaPdoSistBase(TabelaCSV):
    """
    Base para tabelas do arquivo PDO_SIST com validação do número de
    colunas do cabeçalho contra o layout selecionado.
    """

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        pos = file.tell()
        primeira_linha = file.readline()
        if self.__class__.BEGIN_PATTERN in primeira_linha:
            n_cols = len([c for c in primeira_linha.strip().split(";") if c])
            n_esperado = len(self.__class__.COLUMN_NAMES)
            if n_cols != n_esperado:
                versao_sugerida = (
                    '"12"'
                    if n_cols == len(TabelaPdoSist12.COLUMN_NAMES)
                    else '"19"'
                    if n_cols == len(TabelaPdoSist.COLUMN_NAMES)
                    else None
                )
                dica = (
                    f" Utilize version={versao_sugerida} ou omita "
                    "`version` para detecção automática."
                    if versao_sugerida is not None
                    else ""
                )
                raise ValueError(
                    "Layout incompatível em PDO_SIST: o cabeçalho "
                    f"possui {n_cols} colunas, mas o leitor selecionado "
                    f"espera {n_esperado} colunas.{dica}"
                )
        file.seek(pos)
        super().read(file, *args, **kwargs)


class TabelaPdoSist(_TabelaPdoSistBase):
    """
    Bloco com as informações da tabela do arquivo PDO_SIST.
    """

    BEGIN_PATTERN = "------;--------;"
    LINE_MODEL = Line(
        [
            IntegerField(size=6),
            LiteralField(size=8),
            LiteralField(size=6),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            LiteralField(size=12),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "nome_patamar",
        "nome_submercado",
        "cmo",
        "demanda",
        "perdas",
        "geracao_pequenas_usinas",
        "geracao_fixa_barra",
        "geracao_renovavel",
        "geracao_hidraulica",
        "geracao_termica",
        "consumo_elevatorias",
        "importacao",
        "exportacao",
        "corte_carga",
        "saldo",
        "recebimento",
        "geracao_termica_minima",
        "geracao_termica_maxima",
        "energia_armazenada",
    ]
    END_PATTERN = ""


class TabelaPdoSist12(_TabelaPdoSistBase):
    """
    Bloco com as informações da tabela do arquivo PDO_SIST na versão 12.x
    (19 colunas, sem `Grenova`).
    """

    BEGIN_PATTERN = "------;--------;"
    LINE_MODEL = Line(
        [
            IntegerField(size=6),
            LiteralField(size=8),
            LiteralField(size=6),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            LiteralField(size=12),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "nome_patamar",
        "nome_submercado",
        "cmo",
        "demanda",
        "perdas",
        "geracao_pequenas_usinas",
        "geracao_fixa_barra",
        "geracao_hidraulica",
        "geracao_termica",
        "consumo_elevatorias",
        "importacao",
        "exportacao",
        "corte_carga",
        "saldo",
        "recebimento",
        "geracao_termica_minima",
        "geracao_termica_maxima",
        "energia_armazenada",
    ]
    END_PATTERN = ""
