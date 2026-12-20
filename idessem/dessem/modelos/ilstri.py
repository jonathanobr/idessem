import re
from typing import IO, Any, Dict, List, Optional

import pandas as pd  # type: ignore
from cfinterface.components.section import Section


class BlocoTabelaIlstri(Section):
    """
    Bloco com a tabela de vazão do Canal Pereira Barreto (`ils_tri.dat`).
    """

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, BlocoTabelaIlstri):
            return False
        if not (isinstance(self.data, dict) and isinstance(o.data, dict)):
            return False
        for k in ("tabela", "vazao_normal", "vazao_maxima"):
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
        niveis: List[float] = []
        centros: List[float] = []
        desniveis: List[int] = []
        linhas_matriz: List[List[Optional[float]]] = []
        nor_map: Dict[float, float] = {}
        max_map: Dict[float, float] = {}

        def _mapear_tokens(linha: str) -> Dict[int, float]:
            cols: Dict[int, float] = {}
            for m in re.finditer(r"\S+", linha[3:]):
                tok = m.group(0).replace(",", ".")
                try:
                    val = float(tok)
                except ValueError:
                    continue
                centro = 3.0 + 0.5 * (m.start() + m.end())
                idx = min(
                    range(len(centros)),
                    key=lambda j: abs(centros[j] - centro),
                )
                cols[idx] = val
            return cols

        while True:
            linha = file.readline()
            if not linha:
                break
            s = linha.strip()
            if not s or s.startswith("&"):
                continue
            head = linha[:3].strip().upper()
            if head == "NIV" and not niveis:
                for m in re.finditer(r"\S+", linha[3:]):
                    niveis.append(float(m.group(0).replace(",", ".")))
                    centros.append(3.0 + 0.5 * (m.start() + m.end()))
                continue
            if not niveis:
                continue
            if head == "NOR":
                for idx, val in _mapear_tokens(linha).items():
                    nor_map[niveis[idx]] = val
            elif head == "MAX":
                for idx, val in _mapear_tokens(linha).items():
                    max_map[niveis[idx]] = val
            else:
                try:
                    desn = int(head)
                except ValueError:
                    continue
                rm = _mapear_tokens(linha)
                desniveis.append(desn)
                linhas_matriz.append([rm.get(j) for j in range(len(niveis))])

        tabela = pd.DataFrame(
            data=linhas_matriz,
            index=pd.Index(desniveis, name="desnivel_cm"),
            columns=niveis,
            dtype=float,
        )
        df_nor = pd.DataFrame(
            data=[[n, nor_map[n]] for n in niveis if n in nor_map],
            columns=["nivel", "vazao"],
        )
        df_max = pd.DataFrame(
            data=[[n, max_map[n]] for n in niveis if n in max_map],
            columns=["nivel", "vazao"],
        )
        self.data = {
            "tabela": tabela,
            "vazao_normal": df_nor,
            "vazao_maxima": df_max,
        }

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if not isinstance(self.data, dict):
            raise ValueError("Dados do ils_tri.dat não foram lidos com sucesso")
        tabela = self.data.get("tabela")
        if not isinstance(tabela, pd.DataFrame):
            raise ValueError("Tabela do ils_tri.dat ausente")
        niveis = [float(c) for c in tabela.columns]
        file.write("NIV" + "".join(f"{n:7.1f}" for n in niveis) + "\n")
        for desn, row in tabela.iterrows():
            celulas = []
            for c in tabela.columns:
                val = row[c]
                if pd.isna(val):
                    celulas.append("       ")
                else:
                    celulas.append(f"{float(val):7.1f}")
            file.write(f"{int(desn):3d}" + "".join(celulas) + "\n")
        file.write("&\n")
        for chave, rotulo in (
            ("vazao_normal", "NOR"),
            ("vazao_maxima", "MAX"),
        ):
            df_r = self.data.get(chave)
            if isinstance(df_r, pd.DataFrame) and not df_r.empty:
                mapa = {
                    float(r["nivel"]): float(r["vazao"])
                    for _, r in df_r.iterrows()
                }
                celulas = [
                    f"{mapa[n]:7.1f}" if n in mapa else "       "
                    for n in niveis
                ]
                file.write(f"{rotulo}" + "".join(celulas) + "\n")
