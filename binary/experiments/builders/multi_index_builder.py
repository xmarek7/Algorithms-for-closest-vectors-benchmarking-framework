
from binary.algorithms.multi_index_hashing.multi_index_hashing import MultiIndexHashing
from binary.experiments.builders.bcp_builder import BCPBuilder
from common.vectors.binary_vector import BinaryVector


class MultiIndexHashingBuilder(BCPBuilder):
    def __init__(self, radius: int, substr_len: int):
        super().__init__(radius, MultiIndexHashing.NAME)
        self.substr_len = substr_len

    def build(self, L: list[BinaryVector], R: list[BinaryVector]) -> MultiIndexHashing:
        return MultiIndexHashing(L,R, self.radius, substr_len=self.substr_len)

    def params(self) -> str:
        return f"substr_len_{self.substr_len}"