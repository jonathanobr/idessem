from typing import Optional

from cfinterface.files.blockfile import BlockFile

from idessem.dessem.modelos.tolperd import (
    BlocoFatorPerda,
    BlocoMaxIter,
    BlocoNumBlocos,
    BlocoTolerancia,
)


class Tolperd(BlockFile):
    """
    Armazena os parâmetros de tolerância e linearização de perdas elétricas
    do DESSEM (`tolperd.dat`).
    """

    BLOCKS = [
        BlocoNumBlocos,
        BlocoTolerancia,
        BlocoMaxIter,
        BlocoFatorPerda,
    ]

    @property
    def numero_blocos(self) -> Optional[int]:
        """
        Obtém o número de blocos de linearização das perdas.

        :return: O número de blocos.
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoNumBlocos)
        if isinstance(b, BlocoNumBlocos):
            return b.data
        return None

    @numero_blocos.setter
    def numero_blocos(self, v: int) -> None:
        b = self.data.get_blocks_of_type(BlocoNumBlocos)
        if isinstance(b, BlocoNumBlocos):
            b.data = v

    @property
    def tolerancia_mw(self) -> Optional[float]:
        """
        Obtém a tolerância de convergência das perdas em MW.

        :return: A tolerância em MW.
        :rtype: float | None
        """
        b = self.data.get_blocks_of_type(BlocoTolerancia)
        if isinstance(b, BlocoTolerancia):
            return b.data
        return None

    @tolerancia_mw.setter
    def tolerancia_mw(self, v: float) -> None:
        b = self.data.get_blocks_of_type(BlocoTolerancia)
        if isinstance(b, BlocoTolerancia):
            b.data = v

    @property
    def maximo_iteracoes(self) -> Optional[int]:
        """
        Obtém o número máximo de iterações.

        :return: O número máximo de iterações.
        :rtype: int | None
        """
        b = self.data.get_blocks_of_type(BlocoMaxIter)
        if isinstance(b, BlocoMaxIter):
            return b.data
        return None

    @maximo_iteracoes.setter
    def maximo_iteracoes(self, v: int) -> None:
        b = self.data.get_blocks_of_type(BlocoMaxIter)
        if isinstance(b, BlocoMaxIter):
            b.data = v

    @property
    def fator_perda(self) -> Optional[float]:
        """
        Obtém o fator multiplicador das perdas.

        :return: O fator de perda.
        :rtype: float | None
        """
        b = self.data.get_blocks_of_type(BlocoFatorPerda)
        if isinstance(b, BlocoFatorPerda):
            return b.data
        return None

    @fator_perda.setter
    def fator_perda(self, v: float) -> None:
        b = self.data.get_blocks_of_type(BlocoFatorPerda)
        if isinstance(b, BlocoFatorPerda):
            b.data = v
