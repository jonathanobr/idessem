from typing import IO, Any, Dict, List

from cfinterface.components.integerfield import IntegerField
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.floatfield import FloatField
from cfinterface.components.line import Line
from idessem.dessem.modelos.blocos.tabelacsv import TabelaCSV


class _TabelaPdoSistBase(TabelaCSV):
    """
    Base para tabelas do arquivo PDO_SIST com validação do número de
    colunas do cabeçalho e de cada linha de dados contra o layout selecionado.
    """

    @staticmethod
    def _contar_campos_linha(linha: str) -> int:
        texto = linha.rstrip("\r\n").rstrip()
        if texto.endswith(";"):
            texto = texto[:-1]
        return len(texto.split(";"))

    @staticmethod
    def _numero_linha_arquivo(
        file: IO[Any], pos_inicio: int, linhas_lidas: int
    ) -> int:
        try:
            file.seek(0)
            n_antes = 0
            while True:
                atual = file.tell()
                if atual >= pos_inicio:
                    break
                lida = file.readline()
                if not lida or file.tell() <= atual:
                    break
                n_antes += 1
            return n_antes + linhas_lidas
        except Exception:
            return linhas_lidas

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        n_linha = len(self.__class__.LINE_MODEL.fields)
        n_esperado = len(self.__class__.COLUMN_NAMES)
        if n_linha != n_esperado:
            raise RuntimeError(
                f"Número de colunas ({n_esperado}) diferente do"
                f" número de campos da linha ({n_linha})"
            )

        pos_inicio = file.tell()
        primeira_linha = file.readline()
        linhas_lidas = 1
        if self.__class__.BEGIN_PATTERN in primeira_linha:
            n_cols = self._contar_campos_linha(primeira_linha)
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

        # Espera o fim do cabeçalho
        while True:
            linha = file.readline()
            linhas_lidas += 1
            if self.__class__.BEGIN_PATTERN in linha:
                break
            if len(linha) < 3:
                return

        # Lê a tabela validando a quantidade de campos em cada linha
        dados: Dict[str, List[Any]] = {
            c: [] for c in self.__class__.COLUMN_NAMES
        }
        while True:
            linha = file.readline()
            linhas_lidas += 1
            if (len(linha) < 3) or self.__class__.BEGIN_PATTERN in linha:
                self.data = self._monta_df(dados)
                return
            n_campos = self._contar_campos_linha(linha)
            if n_campos != n_esperado:
                num_linha = self._numero_linha_arquivo(
                    file, pos_inicio, linhas_lidas
                )
                raise ValueError(
                    f"Linha {num_linha} malformada em PDO_SIST: "
                    f"encontrados {n_campos} campos, mas eram "
                    f"esperados {n_esperado}."
                )
            dados_linha = self.__class__.LINE_MODEL.read(linha)
            for i, c in enumerate(self.__class__.COLUMN_NAMES):
                dados[c].append(dados_linha[i])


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
