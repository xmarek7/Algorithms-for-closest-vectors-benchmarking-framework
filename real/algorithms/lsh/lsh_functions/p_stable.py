from math import floor
from random import uniform

from common.hash_result import ProjectionResult, HashResult
from common.vectors.float_vector import FloatVector

class PStableProjection:
    """
    Projection on a line defined by a vector self.a and shift self.b.
    It is a base for p-stable LSH
    """
    def __init__(self, a: FloatVector, b: float) -> None:
        """
        :param a: random vector, for  Euclidean distance it is random normal
        :param b: random number from (0,w)
        """
        self.a = a
        self.b = b

    def line_projection(self, v: FloatVector) -> float:
        """
        Only projection on the line
        :param v: projected vector
        :return:
        """
        return self.a.dot_product(v) + self.b

    @classmethod
    def sample_projection(cls, dim: int, upper_shift: float) -> "PStableProjection":
        return PStableProjection(FloatVector.random_vector_from_gauss(dim), uniform(0, upper_shift))


class PStableLSH(PStableProjection):
    """
     LSH functions based on p-stable distributions.
     We use the "a" vector from normal (2-stable) distribution, therefore this
     LSH is suitable for Euclidean distance
    """
    def __init__(self, a: FloatVector, b: float, w: float) -> None:
        """
        :param a: random vector, for  Euclidean distance it is random normal
        :param b: random number from (0,w)
        :param w: chosen width of the segment, proposed to be 4
        """
        super().__init__(a, b)
        self.w = w

    def hash_val(self, v: FloatVector) -> int:
        """
        Hash by projection on a line and cutting it into w-width segments
        :param v: hashes vector
        :return:
        """
        return floor(self.line_projection(v) / self.w)

    @classmethod
    def sample_lsh(cls, dim: int, w: float) -> "PStableLSH":
        return PStableLSH(FloatVector.random_vector_from_gauss(dim), uniform(0, w), w)

class AmplifiedPStableLSH:
    """
    Amplified PStable LSH, consists of k PStable LSH functions
    """
    def __init__(self, functions: list[PStableLSH]) -> None:
        self.functions = functions

    def hash_val(self, v: FloatVector) -> "HashResult":
        return HashResult([f.hash_val(v) for f in self.functions])

    @classmethod
    def sample(cls, dim: int, k: int, w: float) -> "AmplifiedPStableLSH":
        return AmplifiedPStableLSH([PStableLSH.sample_lsh(dim, w) for _ in range(k)])

    def __getitem__(self, index: int) -> PStableLSH:
        return self.functions[index]

    def __len__(self) -> int:
        return len(self.functions)


class AmplifiedPStableProjection:
    """
    Corresponds to several PStable projections at once
    """
    def __init__(self, projections: list[PStableProjection]) -> None:
        self.projections = projections

    def project(self, v: FloatVector) -> "ProjectionResult":
        return ProjectionResult([p.line_projection(v) for p in self.projections])

    @classmethod
    def sample(cls, dim: int, k: int, w: float) -> "AmplifiedPStableProjection":
        return AmplifiedPStableProjection([PStableProjection.sample_projection(dim, w) for _ in range(k)])

    def __getitem__(self, index: int) -> PStableProjection:
        return self.projections[index]

    def __len__(self) -> int:
        return len(self.projections)



