from binary.algorithms.bcp import BinaryBCP
from common.vectors.binary_vector import BinaryVector, BinaryVectorPair

class ExhaustiveSearchBCP(BinaryBCP):
    NAME = "exhaustive"
    def __init__(self, L: list[BinaryVector], R: list[BinaryVector], radius: int):
        super().__init__(L, R, radius, self.NAME)


    def run(self) -> BinaryVectorPair:
        """
        r-BCP naive implementation
        """
        for u in self.L:
            for v in self.R:
                dist = u.hamming_distance(v)
                if dist <= self.radius:
                    return u, v
        assert False


