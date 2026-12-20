from typing import IO, Any, List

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

    __slots__ = ["__linha", "__cabecalhos"]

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
                FloatField(10, 20, decimal_digits=2),
                IntegerField(5, 31),
                IntegerField(1, 37),
            ]
        )
        self.__cabecalhos: List[str] = []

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
        self.__cabecalhos = []
        while True:
            linha = file.readline()
            if not linha:
                break
            s = linha.strip()
            if not s:
                continue
            if s.upper().startswith("RAMP") or s.startswith("&"):
                if not linhas:
                    self.__cabecalhos.append(linha)
                continue
            linhas.append(self.__linha.read(linha))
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
        if self.__cabecalhos:
            for cab in self.__cabecalhos:
                file.write(cab if cab.endswith("\n") else cab + "\n")
        else:
            file.write("RAMP\n")
        if not isinstance(self.data, pd.DataFrame):
            raise ValueError("Dados do rampas.dat não foram lidos com sucesso")
        for _, row in self.data.iterrows():
            vals = [None if pd.isna(row[c]) else row[c] for c in self.COLUNAS]
            file.write(self.__linha.write(vals))
