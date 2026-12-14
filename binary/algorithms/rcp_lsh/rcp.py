from random import sample

from common.hash_result import HashResult
from common.vectors.binary_vector import BinaryVector

ProjectionIndices = list[int]

class RandomCoordinateProjection:
    def __init__(self, indices: ProjectionIndices) -> None:
        """
        :param indices: the random indices selected for the projection
        """
        self.indices = indices

    def hash(self, v: BinaryVector) -> HashResult:
        return HashResult([v[i] for i in self.indices])

    @classmethod
    def sample(cls, dim: int, k: int) -> "RandomCoordinateProjection":
        """
        :param dim: dimension of the projected vectors
        :param k: number of randomly projected coordinates
        """
        return RandomCoordinateProjection(sample(range(dim), k=k))