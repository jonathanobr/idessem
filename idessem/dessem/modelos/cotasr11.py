from typing import IO, Any, List

import pandas as pd  # type: ignore
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.section import Section


class BlocoCotasR11(Section):
    """
    Bloco com o histórico das cotas anteriores da Régua 11 de Itaipu
    (`cotasr11.dat`).
    """

    __slots__ = ["__linha", "__cabecalhos"]

    COLUNAS = ["dia", "hora", "meia_hora", "cota"]

    def __init__(
        self, previous: Any = None, next: Any = None, data: Any = None
    ) -> None:
        super().__init__(previous, next, data)
        self.__linha = Line(
            [
                IntegerField(2, 0),
                IntegerField(2, 3),
                IntegerField(1, 6),
                FloatField(10, 16, decimal_digits=2),
            ]
        )
        self.__cabecalhos: List[str] = []

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoCotasR11):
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
            if s.startswith("&"):
                if not linhas:
                    self.__cabecalhos.append(linha)
                continue
            linhas.append(self.__linha.read(linha))
        df = pd.DataFrame(data=linhas, columns=self.COLUNAS)
        if not df.empty:
            df = df.astype(
                {
                    "dia": int,
                    "hora": int,
                    "meia_hora": int,
                    "cota": float,
                }
            )
        self.data = df

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        for cab in self.__cabecalhos:
            file.write(cab if cab.endswith("\n") else cab + "\n")
        if not isinstance(self.data, pd.DataFrame):
            raise ValueError(
                "Dados do cotasr11.dat não foram lidos com sucesso"
            )
        for _, row in self.data.iterrows():
            vals = [None if pd.isna(row[c]) else row[c] for c in self.COLUNAS]
            file.write(self.__linha.write(vals))
