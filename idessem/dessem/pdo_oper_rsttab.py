from typing import Optional

import pandas as pd  # type: ignore

from idessem.dessem.modelos.arquivos.arquivocsv import (
    ArquivoCSV,
    DataEstudo,
    VersaoModelo,
)
from idessem.dessem.modelos.pdo_oper_rsttab import TabelaPdoOperRsttab


class PdoOperRsttab(ArquivoCSV):
    """
    Armazena os dados de saída referentes à operação das restrições
    tabulares (`PDO_OPER_RSTTAB`).
    """

    BLOCKS = [VersaoModelo, DataEstudo, TabelaPdoOperRsttab]
    ENCODING = "iso-8859-1"

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com informações das restrições de segurança tabulares.

        :return: A tabela como um dataframe.
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
