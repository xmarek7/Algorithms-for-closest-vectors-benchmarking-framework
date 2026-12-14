from time import time

from binary.experiments.test_cases.bcp_test_case import BCPTestCase
from binary.experiments.test_cases.test_case_generator import BCPTestCaseGenerator
from common.seed_setter import set_seed, VectorType
from common.vectors.binary_vector import BinaryVector, BinaryVectorPair
from random import sample, randint

class UniformTestCaseGenerator(BCPTestCaseGenerator):
    def __init__(self, dim: int, size: int, dist: int) -> None:
        """
        :param dim: dimension of generated vectors
        :param size: number of generates vectors in each list
        :param dist: distance of the implanted pair
        """
        self.dim = dim
        self.size = size
        self.dist = dist

    def generate(self, i: int) -> BCPTestCase:
        """
        :param i: test case index
        :return:
        """
        set_seed(VectorType.BINARY, self.dim, self.size, self.dist, i)
        L = self._make_vector_list()
        R = self._make_vector_list()

        a, b = self._make_implanted_pair()
        if randint(0, 1) == 1:
            # randomly select how the implanted pair will be distributed between the sets
            b, a = a, b

        # insert the implanted pair on random positions in the sets
        a_id = randint(0, len(L) - 1)
        b_id = randint(0, len(R) - 1)
        a.id = a_id
        b.id = b_id
        L[a_id] = a
        R[b_id] = b

        return BCPTestCase(L, R, self.dist, a, b, i)

    def _make_vector_list(self) -> list[BinaryVector]:
        return [BinaryVector.random_vector(self.dim, i) for i in range(self.size)]

    def _make_implanted_pair(self) -> BinaryVectorPair:
        """
        Generates one random binary vector. Then creates a second vector by flipping "distance" bits of the original one,
        creating a vector pair with "distance" hamming dist
        """
        v = BinaryVector.random_vector(self.dim)
        u = BinaryVector(v.values.copy())

        # randomly select indices to flip bits
        for i in sample(range(self.dim), k=self.dist):
            u.flip_bit(i)

        assert v.hamming_distance(u) == self.dist
        return v, u










