from typing import IO, Any, Dict, List

import pandas as pd  # type: ignore
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField
from cfinterface.components.section import Section


class BlocoTrajetorias(Section):
    """
    Bloco com as trajetórias de acionamento e desligamento de unidades
    geradoras termelétricas do arquivo `rampas.dat`.
    """

    __slots__ = [
        "__linha",
        "__comentarios_por_posicao",
        "__comentarios_finais",
        "__tem_fim",
    ]

    COLUNAS = [
        "codigo_usina",
        "codigo_unidade",
        "codigo_configuracao",
        "tipo_ciclo",
        "tipo_trajetoria",
        "potencia",
        "tempo",
        "flag_meia_hora",
    ]

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                IntegerField(4, 0),
                IntegerField(3, 4),
                IntegerField(3, 8),
                LiteralField(1, 13),
                LiteralField(1, 17),
                FloatField(10, 20, decimal_digits=3),
                IntegerField(5, 31),
                IntegerField(1, 37),
            ]
        )
        self.__comentarios_por_posicao: Dict[int, List[str]] = {}
        self.__comentarios_finais: List[str] = []
        self.__tem_fim: bool = False

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoTrajetorias):
            return False
        if not (
            isinstance(self.data, pd.DataFrame)
            and isinstance(o.data, pd.DataFrame)
        ):
            return False
        return bool(self.data.equals(o.data))

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        linhas: List[List[Any]] = []
        self.__comentarios_por_posicao = {}
        self.__comentarios_finais = []
        self.__tem_fim = False
        while True:
            linha = file.readline()
            if not linha:
                break
            s = linha.strip()
            if not s:
                continue
            if s.upper() == "FIM":
                self.__tem_fim = True
                break
            if s.upper().startswith("RAMP") or s.startswith("&"):
                pos = len(linhas)
                self.__comentarios_por_posicao.setdefault(pos, []).append(linha)
                continue
            linhas.append(self.__linha.read(linha))
        self.__comentarios_finais = self.__comentarios_por_posicao.pop(
            len(linhas), []
        )
        df = pd.DataFrame(data=linhas, columns=self.COLUNAS)
        if not df.empty:
            df = df.astype(
                {
                    "codigo_usina": "Int64",
                    "codigo_unidade": "Int64",
                    "codigo_configuracao": "Int64",
                    "tipo_ciclo": str,
                    "tipo_trajetoria": str,
                    "potencia": float,
                    "tempo": "Int64",
                    "flag_meia_hora": "Int64",
                }
            )
        self.data = df

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if not isinstance(self.data, pd.DataFrame):
            raise ValueError("Dados do rampas.dat não foram lidos com sucesso")
        n_linhas = len(self.data)
        cabecalho_inicial = self.__comentarios_por_posicao.get(0, [])
        tem_ramp = any(
            c.strip().upper().startswith("RAMP")
            for c in (
                cabecalho_inicial if n_linhas > 0 else self.__comentarios_finais
            )
        )
        if not tem_ramp:
            file.write("RAMP\n")
        for pos, (_, row) in enumerate(self.data.iterrows()):
            for comentario in self.__comentarios_por_posicao.get(pos, []):
                file.write(
                    comentario
                    if comentario.endswith("\n")
                    else comentario + "\n"
                )
            vals = [None if pd.isna(row[c]) else row[c] for c in self.COLUNAS]
            file.write(self.__linha.write(vals))
        for pos in sorted(
            k for k in self.__comentarios_por_posicao if k >= n_linhas
        ):
            for comentario in self.__comentarios_por_posicao[pos]:
                file.write(
                    comentario
                    if comentario.endswith("\n")
                    else comentario + "\n"
                )
        for comentario in self.__comentarios_finais:
            file.write(
                comentario if comentario.endswith("\n") else comentario + "\n"
            )
        if self.__tem_fim:
            file.write("FIM\n")
