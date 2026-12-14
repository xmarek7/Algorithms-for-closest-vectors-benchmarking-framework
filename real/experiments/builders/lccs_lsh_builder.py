from real.algorithms.lsh.lccs_lsh.lccs_lsh import LCCS_LSH
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class LCCS_LSHBuilder(NNBuilder):
    def __init__(self, string_len: int, w: int, search_strings: int):
        super().__init__("lccs_lsh")
        self.string_len = string_len
        self.w = w
        self.search_strings = search_strings

    def build(self, P: list[FloatVector]) -> LCCS_LSH:
        return LCCS_LSH(
            P=P,
            string_len=self.string_len,
            w=self.w,
            search_strings=self.search_strings,
        )

    def params(self) -> str:
        return f"k_{self.string_len}_w_{self.w}_probes_{self.search_strings}"

