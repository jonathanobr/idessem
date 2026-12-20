from typing import IO, Any

from cfinterface.components.block import Block


class _BlocoParametroTolperd(Block):
    """
    Classe base para blocos chave-valor de `tolperd.dat`.
    """

    END_PATTERN = ""
    CHAVE_ESCRITA = ""

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, self.__class__):
            return False
        return bool(self.data == o.data)

    def _ler_valor(self, linha: str) -> str:
        toks = linha.strip().split()
        return toks[1] if len(toks) >= 2 else ""

    def write(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        if self.data is not None:
            file.write(f"{self.__class__.CHAVE_ESCRITA} {self.data}\n")


class BlocoNumBlocos(_BlocoParametroTolperd):
    """
    Bloco com o número de blocos de linearização das perdas.
    """

    BEGIN_PATTERN = r"^(?:NUMBLOC|NBLOC|BLOCOS)\b"
    CHAVE_ESCRITA = "NUMBLOC"

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        linha = file.readline()
        raw = self._ler_valor(linha)
        self.data = int(raw) if raw else None


class BlocoTolerancia(_BlocoParametroTolperd):
    """
    Bloco com a tolerância em MW das perdas.
    """

    BEGIN_PATTERN = r"^(?:TOLERANCIA|TOL)\b"
    CHAVE_ESCRITA = "TOLERANCIA"

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        linha = file.readline()
        raw = self._ler_valor(linha).replace(",", ".")
        self.data = float(raw) if raw else None


class BlocoMaxIter(_BlocoParametroTolperd):
    """
    Bloco com o número máximo de iterações de perdas.
    """

    BEGIN_PATTERN = r"^(?:MAXITER|NITER)\b"
    CHAVE_ESCRITA = "MAXITER"

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        linha = file.readline()
        raw = self._ler_valor(linha)
        self.data = int(raw) if raw else None


class BlocoFatorPerda(_BlocoParametroTolperd):
    """
    Bloco com o fator multiplicador das perdas.
    """

    BEGIN_PATTERN = r"^FATOR\b"
    CHAVE_ESCRITA = "FATOR"

    def read(self, file: IO[Any], *args: Any, **kwargs: Any) -> None:  # type: ignore[override]
        linha = file.readline()
        raw = self._ler_valor(linha).replace(",", ".")
        self.data = float(raw) if raw else None
