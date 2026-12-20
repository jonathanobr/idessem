from typing import IO, Any, List

import pandas as pd  # type: ignore
from cfinterface.components.section import Section


class SecaoIndiceLibs(Section):
    """
    Seção de roteamento do arquivo `indice.csv` / `indices.csv` da LIBS.
    Aceita linhas de 2 colunas (`mnemonico;arquivo`) ou 3 colunas
    (`mnemonico;descricao;arquivo`), ignorando comentários e espaços à esquerda.
    """

    COLUNAS = ["mnemonico", "descricao", "arquivo"]

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, SecaoIndiceLibs):
            return False
        if not (
            isinstance(self.data, pd.DataFrame)
            and isinstance(o.data, pd.DataFrame)
        ):
            return False
        return bool(self.data.equals(o.data))

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        linhas: List[List[str]] = []
        while True:
            linha = file.readline()
            if not linha:
                break
            s = linha.strip()
            if not s or s.startswith("&") or ";" not in s:
                continue
            partes = [p.strip() for p in s.split(";")]
            if len(partes) < 2:
                continue
            mnem = partes[0]
            if len(partes) >= 3:
                desc = partes[1]
                arq = partes[2]
            else:
                desc = ""
                arq = partes[1]
            if mnem and arq:
                linhas.append([mnem, desc, arq])
        self.data = pd.DataFrame(data=linhas, columns=self.COLUNAS)

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if not isinstance(self.data, pd.DataFrame):
            raise ValueError("Dados do indice.csv não foram lidos com sucesso")
        for _, row in self.data.iterrows():
            mnem = str(row["mnemonico"]).strip()
            desc = (
                ""
                if pd.isna(row["descricao"])
                else str(row["descricao"]).strip()
            )
            arq = str(row["arquivo"]).strip()
            file.write(f"{mnem};{desc};{arq}\n")
