from common.utils import Permutation
from common.vectors.binary_vector import BinaryVector


class PermutatedVector:
    def __init__(self, permutation: Permutation, v: BinaryVector):
        self.permutation = permutation
        self.v = v

    def __getitem__(self, index: int) -> int:
        return self.v[self.permutation[index]]