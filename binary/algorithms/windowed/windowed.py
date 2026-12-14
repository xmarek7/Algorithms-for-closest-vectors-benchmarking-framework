from math import log2, sqrt

from binary.algorithms.bcp import BinaryBCP
from binary.algorithms.windowed.permutated_vector import PermutatedVector
from common.vectors.binary_vector import BinaryVector, BinaryVectorPair
from common.utils import Permutation, create_random_permutation, binary_entropy_inv, binom_general

BlockIndex = tuple[int, int]
WeightCriteria = int

EXACT = 0
DEVIATION = 1
AT_MOST = 2



class WindowedRBCP(BinaryBCP):
    """
    based on paper:
    Esser, Andre, Robert Kübler, and Floyd Zweydinger. "A faster algorithm for finding closest pairs in hamming metric."
    arXiv preprint arXiv:2102.02597 (2021)

     https://github.com/FloydZ/NNAlgorithm/blob/master/src/windowed_nn_v2.h
    """
    NAME = "windowed"
    def __init__(self, L: list[BinaryVector], R: list[BinaryVector], radius: int, size: int, branches: int,
                 weight_criteria: WeightCriteria, epsilon: None | int = None) -> None:
        """
        :param L: the first searched set of binary vectors
        :param R: the second searched set of binary vectors
        :param radius: the searched radius
        :param branches:  the branching factor of the depth-first search
        """
        super().__init__(L, R, radius, self.NAME)
        assert weight_criteria == EXACT or weight_criteria == AT_MOST or weight_criteria == DEVIATION
        assert (epsilon is not None and weight_criteria == DEVIATION) or epsilon is None
        assert radius / self.dim < 0.5
        self.size_threshold = size
        self.criteria = weight_criteria
        self.epsilon = epsilon


        # the following parameters are all set according to Equation 8 from the paper
        self.block_count_r = min(round(self.dim / (log2(self.dim) ** 2)), 8)
        #self.block_count_r = 8
        self.block_size_k = self.dim // self.block_count_r  # d should be divisible by r (from paper), reality is different
        self.P = (self.dim + 1) ** (self.block_count_r + 1)


        self.gamma = self.radius / self.dim
        self.delta = self._calc_delta()
        self.q = self._calc_q()

        self.branch_factor = branches
        self.delta_k = int(self.delta * self.block_size_k)

    def _calc_delta(self) -> float:
        lambda_ = log2(len(self.L)) / self.dim
        delta_star = binary_entropy_inv(1 - lambda_)

        if self.gamma <= 2 * delta_star * (1 - delta_star):
            return delta_star
        else:
            return  0.5 * (1 - sqrt(1 - 2 * self.gamma))


    def _calc_q(self) -> float:
        first = binom_general(self.gamma * self.block_size_k, self.gamma * self.block_size_k * 0.5)
        second = binom_general((1 - self.gamma) * self.block_size_k, (self.delta - self.gamma / 2) * self.block_size_k)
        return first * second * (0.5 ** self.block_size_k)


    def run(self) -> BinaryVectorPair:
        """
        Depth-first variant of the Algorithm 1. This approach was described (and implemented)
         in the experiment part of the paper
        """
        p_i = 0
        while True:
            permutation = create_random_permutation(self.dim)
            A = WindowedRBCP._permutate_vectors(self.L, permutation)
            B = WindowedRBCP._permutate_vectors(self.R, permutation)
            res = self._run_depth_rec(A, B, 0)
            if res is not None:
                return res
            p_i += 1

        assert False


    def _run_depth_rec(self, A: list[PermutatedVector], B: list[PermutatedVector], i: int) -> BinaryVectorPair | None:
        """
        Helper method for performing the depth first search
        :param A:
        :param B:
        :param i:
        :return:
        """
        if i >= self.block_count_r or ((len(A) <= self.size_threshold and len(B) <= self.size_threshold)):
            return self._leaf_naive_search(A, B)

        for n_i in range(self.branch_factor):
            z = BinaryVector.random_vector(self.block_size_k)
            block_i = self._block_indices(i + 1)

            A_filtered = self._filter_set(A, z, block_i)
            B_filtered = self._filter_set(B, z, block_i)

            res = self._run_depth_rec(A_filtered, B_filtered, i + 1)
            if res is not None:
                return res
        return None


    ########### Helper Methods

    @classmethod
    def _permutate_vectors(cls, V: list[BinaryVector], permutation: Permutation) -> list[PermutatedVector]:
        """
        Performs bitwise permutation on each vector. The original vector
         is needed at the finishing steps of the whole algorithm.

        :return: list with tuples (permutated vector, original vector)
        """
        return [PermutatedVector(permutation, v) for v in V]


    def _block_indices(self, i: int) -> BlockIndex:
        """
        Returns the start and end index of the i-th block. As per Definition 2 in the paper. d should be divisible by r
        Different from the formula, because in Python indexes are from 0, not from 1

        """
        return (i - 1) * (self.dim // self.block_count_r), i * (self.dim // self.block_count_r) - 1

    def _leaf_naive_search(self, A: list[PermutatedVector], B: list[PermutatedVector]) -> BinaryVectorPair | None:
        """
        The finishing naive search over the small instance of BCP. We need to have dedicated variant because
        during the calculation, we need to store both the permutated, and the original vector.
        """
        for perm_u in A:
            for perm_v in B:
                self.compares += 1
                if perm_u.v.hamming_distance(perm_v.v) == self.radius:
                    return perm_u.v, perm_v.v
        return None

    def _filter_set(self, V: list[PermutatedVector], z: BinaryVector, block_i: BlockIndex) -> list[PermutatedVector]:
        """
        """
        filtered = []
        for perm_v in V:
            if self._check_weight_condition(perm_v, z, block_i):
                filtered.append(perm_v)
        return filtered

    def _check_weight_condition(self, v: PermutatedVector, z: BinaryVector, block_i: BlockIndex) -> bool:
        """
        We check the weight criterion on i-th block after adding a random vector z to this block
        EXACT - weight is delta * k

        """
        weight = 0
        start, end = block_i
        for i in range(self.block_size_k):
            x = v[start + i]
            y = z[i]
            weight += (x + y) % 2
        if self.criteria == EXACT:
            return weight == self.delta_k
        elif self.criteria == DEVIATION:
            return abs(self.delta_k - weight) <= self.epsilon
        elif self.criteria == AT_MOST:
            return weight <= self.delta_k
        assert False




