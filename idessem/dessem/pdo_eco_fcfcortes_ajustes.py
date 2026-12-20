from typing import Optional

import pandas as pd  # type: ignore

from idessem.dessem.modelos.arquivos.arquivocsv import (
    ArquivoCSV,
    DataEstudo,
    VersaoModelo,
)
from idessem.dessem.modelos.pdo_eco_fcfcortes import (
    TabelaPdoEcoFcfCortes,
    TabelaPdoEcoFcfCortes19,
)


class PdoEcoFcfCortesAjustes(ArquivoCSV):
    """
    Armazena os dados de eco dos cortes da FCF com ajustes
    (`PDO_ECO_FCFCORTES_AJUSTES`).
    """

    BLOCKS = [VersaoModelo, DataEstudo, TabelaPdoEcoFcfCortes]
    VERSIONS = {
        "19": [VersaoModelo, DataEstudo, TabelaPdoEcoFcfCortes19],
        "20.1": [VersaoModelo, DataEstudo, TabelaPdoEcoFcfCortes],
    }
    ENCODING = "iso-8859-1"

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com informações dos cortes da FCF com ajustes.

        :return: A tabela como um dataframe.
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
