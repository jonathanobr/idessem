from typing import Optional

import pandas as pd  # type: ignore

from idessem.dessem.modelos.arquivos.arquivocsv import (
    ArquivoCSV,
    DataEstudo,
    VersaoModelo,
)
from idessem.dessem.modelos.pdo_restoper import TabelaPdoRestoper


class PdoRestoper(ArquivoCSV):
    """
    Armazena os dados de saída referentes às restrições operativas
    (`PDO_RESTOPER`).
    """

    BLOCKS = [VersaoModelo, DataEstudo, TabelaPdoRestoper]
    ENCODING = "iso-8859-1"

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com informações das restrições operativas.

        :return: A tabela como um dataframe.
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
