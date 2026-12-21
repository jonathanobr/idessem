from os.path import isfile
from typing import Any, Optional, Union

import pandas as pd  # type: ignore

from idessem.dessem.modelos.arquivos.arquivocsv import (
    ArquivoCSV,
    DataEstudo,
    VersaoModelo,
)
from idessem.dessem.modelos.pdo_sist import TabelaPdoSist, TabelaPdoSist12


class PdoSist(ArquivoCSV):
    """
    Armazena os dados das saídas referentes aos submercados.

    Essa classe lida com as informações de saída fornecidas pelo arquivo PDO_SIST.

    Na leitura sem `version` explícito, o layout é detectado automaticamente
    pelo número de colunas do cabeçalho da tabela (`19` colunas sem `Grenova`
    seleciona `"12"`; `20` colunas com `Grenova` seleciona `"19"`). Caso uma
    versão explícita incompatível com o cabeçalho seja informada, ou uma linha
    de dados apresente quantidade de campos diferente do layout selecionado, é
    levantado `ValueError`.
    """

    BLOCKS = [VersaoModelo, DataEstudo, TabelaPdoSist]
    VERSIONS = {
        "12": [VersaoModelo, DataEstudo, TabelaPdoSist12],
        "19": [VersaoModelo, DataEstudo, TabelaPdoSist],
    }
    ENCODING = "iso-8859-1"

    @classmethod
    def __detecta_versao(cls, content: Union[str, bytes]) -> Optional[str]:
        def _inferir_de_linhas(linhas: Any) -> Optional[str]:
            for linha in linhas:
                if TabelaPdoSist.BEGIN_PATTERN in linha:
                    n_cols = len([c for c in linha.strip().split(";") if c])
                    if n_cols == len(TabelaPdoSist12.COLUMN_NAMES):
                        return "12"
                    if n_cols == len(TabelaPdoSist.COLUMN_NAMES):
                        return "19"
                    return None
            return None

        if isinstance(content, bytes):
            texto = content.decode(cls.ENCODING, errors="ignore")
            return _inferir_de_linhas(texto.splitlines())
        try:
            eh_arquivo = (
                "\n" not in content and "\r" not in content and isfile(content)
            )
        except (OSError, ValueError):
            eh_arquivo = False
        if eh_arquivo:
            with open(
                content, "r", encoding=cls.ENCODING, errors="ignore"
            ) as fp:
                return _inferir_de_linhas(fp)
        return _inferir_de_linhas(content.splitlines())

    @classmethod
    def read(
        cls,
        content: Union[str, bytes],
        *args: Any,
        version: Optional[str] = None,
        **kwargs: Any,
    ) -> "PdoSist":
        if version is None:
            version = cls.__detecta_versao(content)
        arq = super().read(content, *args, version=version, **kwargs)
        assert isinstance(arq, PdoSist)
        return arq

    @property
    def tabela(self) -> Optional[pd.DataFrame]:
        """
        Obtém a tabela com informações referente a operação por submercado.

        - estagio (`int`)
        - nome_patamar (`str`)
        - nome_submercado (`str`)
        - cmo (`float`)
        - demanda (`float`)
        - perdas (`str`)
        - geracao_pequenas_usinas (`float`)
        - geracao_fixa_barra (`float`)
        - geracao_renovavel (`float`)
        - geracao_hidraulica (`float`)
        - geracao_termica (`float`)
        - consumo_elevatorias (`float`)
        - importacao (`float`)
        - exportacao (`float`)
        - corte_carga (`float`)
        - saldo (`float`)
        - recebimento (`float`)
        - geracao_termica_minima (`float`)
        - geracao_termica_maxima (`float`)
        - energia_armazenada (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        df = self._tabela()
        if df is not None and "geracao_renovavel" not in df.columns:
            df.insert(8, "geracao_renovavel", None)
        return df
