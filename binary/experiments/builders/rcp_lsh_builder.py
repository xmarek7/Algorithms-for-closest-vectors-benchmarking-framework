
from binary.algorithms.rcp_lsh.rcp_lsh import RCP_LSH
from binary.experiments.builders.bcp_builder import BCPBuilder
from common.vectors.binary_vector import BinaryVector


class RCP_LSHBuilder(BCPBuilder):
    def __init__(self, radius: int, k: int):
        super().__init__(radius, RCP_LSH.NAME)
        self.k = k


    def build(self, L: list[BinaryVector], R: list[BinaryVector]) -> RCP_LSH:
        return RCP_LSH(L, R, self.radius, self.k)

    def params(self) -> str:
        return f"k_{self.k}"