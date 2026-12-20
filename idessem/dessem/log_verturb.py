from typing import Optional

import pandas as pd  # type: ignore

from idessem.dessem.modelos.arquivos.arquivocsv import (
    ArquivoCSV,
    DataEstudo,
    VersaoModelo,
)
from idessem.dessem.modelos.log_verturb import TabelaLogVerturb


class LogVerturb(ArquivoCSV):
    """
    Armazena as ocorrências de vertimento turbinável (`LOG_VERTURB`).
    """

    BLOCKS = [VersaoModelo, DataEstudo, TabelaLogVerturb]
    ENCODING = "iso-8859-1"

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com ocorrências de vertimento turbinável.

        :return: A tabela como um dataframe.
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
