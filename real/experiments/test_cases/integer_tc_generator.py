from math import sqrt
from random import choice, randint
from time import time

from real.experiments.test_cases.nn_test_case import NNTestCase
from common.seed_setter import set_seed, VectorType
from common.vectors.float_vector import FloatVector
from real.experiments.test_cases.nn_test_case_generator import NNTestCaseGenerator

ImplantedPair = tuple[FloatVector, FloatVector]

class NNIntegerTestCaseGenerator(NNTestCaseGenerator):
    def __init__(self, dim: int, size: int, dist: float, dist_margin: float, min_val: int, max_val: int, n_queries: int) -> None:
        """
        :param dim: dimension of vectors
        :param min_val: min possible vector coordinate
        :param max_val: max possible vector coordinate
        :param dist: distance of the implanted pair
        :param dist_margin: margin for the distance of the implanted pair
        :param size: length of the created vector list
        """
        self.dim = dim
        self.min_val = min_val
        self.max_val = max_val
        self.possible_vals = max_val - min_val + 1
        self.size = size
        self.dist = dist
        self.dist_margin = dist_margin
        self.n_queries = n_queries
        assert self.possible_vals == self.dim # remove if we use different settings

    def generate(self, index: int) -> NNTestCase:
        """
        Generates a test case
        :param index: index of the test case
        """
        set_seed(VectorType.INTEGER, self.dim, self.size, int(self.dist), index)
        P = self._rand_vectors_list(self.size)
        a,b = self._make_implanted_pair()
        actual_dist = a.euclidean_distance(b)
        if  randint(1, 2) == 2:
            b,a = a,b # randomly select which vector from the implanted pair will be in the list P
        i = randint(0, self.size - 1) # insert the vector at random position in the list
        P[i] = a
        a.id = i
        queries = self._rand_vectors_list(self.n_queries)
        return NNTestCase(
            P=P,
            answer=a,
            query=b,
            queries = queries,
            test_dist=self.dist,
            index=index,
            actual_dist=actual_dist
            )

    def _make_delta(self) -> FloatVector:
        """
        creates a difference vector for the implanted pair
        """
        delta = FloatVector([0.0 for _ in range(self.dim)])
        possible = list(range(self.dim))
        norm_ = 0

        while not self.dist - self.dist_margin <= sqrt(norm_) <= self.dist + self.dist_margin:
            i = choice(possible)
            step = choice(range(1, max(2, self.possible_vals // 10)))
            #step = 1
            delta.values[i] += step

            new_diff = (delta.values[i]) ** 2
            old_diff = (delta.values[i] - step) ** 2
            new_norm = norm_ + new_diff - old_diff

            if delta.values[i] >= self.possible_vals or sqrt(new_norm) > self.dist + self.dist_margin:
                delta.values[i] -= step
                possible.remove(i)
            else:
                norm_ = new_norm
            assert 0 <= delta[i] < self.possible_vals

        assert self.dist - self.dist_margin <= delta.norm() <= self.dist + self.dist_margin
        return delta

    def _make_implanted_pair(self) -> ImplantedPair:
        """
        creates and implanted pair
        distance of the implanted pair is in dist +- dist_margin
        """
        a_vals = []
        b_vals = []
        delta = self._make_delta()
        for i in range(self.dim):
            x = randint(self.min_val, int(self.max_val - delta[i]))
            y = x + delta[i]
            assert self.min_val <= x <= self.max_val
            assert self.min_val <= y <= self.max_val
            if randint(0, 1) == 1:
                # random flip of the coordinates to prevent bias
                y, x = x, y
            a_vals.append(x)
            b_vals.append(y)
        a = FloatVector(a_vals)
        b = FloatVector(b_vals)
        assert a.euclidean_distance(b)
        return a, b

    def _rand_vector(self) -> FloatVector:
        return FloatVector.random_int_vector_uniform(self.dim, self.min_val, self.max_val)

    def _rand_vectors_list(self, length: int) -> list[FloatVector]:
        return [FloatVector.random_int_vector_uniform(self.dim, self.min_val, self.max_val, i) for i in range(length)]




