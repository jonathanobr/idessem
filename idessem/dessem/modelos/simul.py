from typing import IO, Any, Dict, List

import pandas as pd  # type: ignore
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.section import Section


class BlocoSimul(Section):
    """
    Bloco completo do arquivo `simul.dat` (cabeçalho, `DISC`, `VOLI` e `OPER`).
    """

    __slots__ = ["__linha_cab", "__linha_disc", "__linha_voli", "__linha_oper"]

    COLS_CAB = [
        "dia_inicial",
        "hora_inicial",
        "meia_hora_inicial",
        "mes_inicial",
        "ano_inicial",
        "flag_operuh",
    ]
    COLS_DISC = ["dia", "hora", "meia_hora", "duracao", "flag_operuh"]
    COLS_VOLI = ["codigo_usina", "nome_usina", "volume_inicial"]
    COLS_OPER = [
        "codigo_usina",
        "tipo_entidade",
        "nome_usina",
        "dia_inicial",
        "hora_inicial",
        "meia_hora_inicial",
        "dia_final",
        "hora_final",
        "meia_hora_final",
        "tipo_vazao_natural",
        "vazao_natural",
        "tipo_vazao_retirada",
        "vazao_retirada",
        "geracao",
    ]

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha_cab = Line(
            [
                IntegerField(2, 4),
                IntegerField(2, 7),
                IntegerField(1, 10),
                IntegerField(2, 13),
                IntegerField(4, 17),
                IntegerField(1, 22),
            ]
        )
        self.__linha_disc = Line(
            [
                IntegerField(2, 4),
                IntegerField(2, 7),
                IntegerField(1, 10),
                FloatField(5, 14, decimal_digits=2),
                IntegerField(1, 20),
            ]
        )
        self.__linha_voli = Line(
            [
                IntegerField(3, 4),
                LiteralField(12, 9),
                FloatField(10, 24, decimal_digits=2),
            ]
        )
        self.__linha_oper = Line(
            [
                IntegerField(3, 4),
                LiteralField(1, 7),
                LiteralField(12, 9),
                IntegerField(2, 23),
                IntegerField(2, 26),
                IntegerField(1, 29),
                IntegerField(2, 31),
                IntegerField(2, 34),
                IntegerField(1, 37),
                IntegerField(1, 39),
                FloatField(10, 41, decimal_digits=2),
                IntegerField(1, 52),
                FloatField(10, 54, decimal_digits=2),
                FloatField(10, 64, decimal_digits=2),
            ]
        )

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoSimul):
            return False
        if not (isinstance(self.data, dict) and isinstance(o.data, dict)):
            return False
        if self.data.get("cabecalho") != o.data.get("cabecalho"):
            return False
        for k in ("disc", "voli", "oper"):
            d1 = self.data.get(k)
            d2 = o.data.get(k)
            if not (
                isinstance(d1, pd.DataFrame) and isinstance(d2, pd.DataFrame)
            ):
                if d1 != d2:
                    return False
            elif not d1.equals(d2):
                return False
        return True

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        cabecalho: Dict[str, Any] = {}
        disc_rows: List[List[Any]] = []
        voli_rows: List[List[Any]] = []
        oper_rows: List[List[Any]] = []
        bloco_atual: str = ""

        while True:
            linha = file.readline()
            if not linha:
                break
            s = linha.strip()
            if not s or s.startswith("&"):
                continue
            tok0 = s.split()[0].upper()
            if tok0 in ("DISC", "VOLI", "OPER"):
                bloco_atual = tok0
                continue
            if tok0.startswith("FIM"):
                bloco_atual = ""
                continue
            if not bloco_atual:
                vals_cab = self.__linha_cab.read(linha)
                if vals_cab[0] is not None and vals_cab[4] is not None:
                    cabecalho = dict(zip(self.COLS_CAB, vals_cab))
            elif bloco_atual == "DISC":
                disc_rows.append(self.__linha_disc.read(linha))
            elif bloco_atual == "VOLI":
                voli_rows.append(self.__linha_voli.read(linha))
            elif bloco_atual == "OPER":
                oper_rows.append(self.__linha_oper.read(linha))

        self.data = {
            "cabecalho": cabecalho,
            "disc": pd.DataFrame(data=disc_rows, columns=self.COLS_DISC),
            "voli": pd.DataFrame(data=voli_rows, columns=self.COLS_VOLI),
            "oper": pd.DataFrame(data=oper_rows, columns=self.COLS_OPER),
        }

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if not isinstance(self.data, dict):
            raise ValueError("Dados do simul.dat não foram lidos com sucesso")
        cab = self.data.get("cabecalho") or {}
        if cab:
            file.write(
                self.__linha_cab.write([cab.get(c) for c in self.COLS_CAB])
            )
        for chave, marcador, linha_fmt, cols in (
            ("disc", "DISC", self.__linha_disc, self.COLS_DISC),
            ("voli", "VOLI", self.__linha_voli, self.COLS_VOLI),
            ("oper", "OPER", self.__linha_oper, self.COLS_OPER),
        ):
            df = self.data.get(chave)
            if isinstance(df, pd.DataFrame) and not df.empty:
                file.write(f"{marcador}\n")
                for _, row in df.iterrows():
                    vals = [None if pd.isna(row[c]) else row[c] for c in cols]
                    file.write(linha_fmt.write(vals))
                file.write("FIM\n")
