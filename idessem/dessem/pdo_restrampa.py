from typing import Optional

import pandas as pd  # type: ignore

from idessem.dessem.modelos.arquivos.arquivocsv import (
    ArquivoCSV,
    DataEstudo,
    VersaoModelo,
)
from idessem.dessem.modelos.pdo_restrampa import TabelaPdoRestrampa


class PdoRestrampa(ArquivoCSV):
    """
    Armazena os dados de saída referentes às restrições de rampa
    (`PDO_RESTRAMPA`).
    """

    BLOCKS = [VersaoModelo, DataEstudo, TabelaPdoRestrampa]
    ENCODING = "iso-8859-1"

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com informações das restrições de rampa.

        :return: A tabela como um dataframe.
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
