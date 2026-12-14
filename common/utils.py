from math import log2, gamma
from random import sample, randint
from typing import TypeVar, Generic

from common.vectors.float_vector import FloatVector

Indices = list[int]


def generate_random_indices(d: int, k: int) -> Indices:
    return sample(range(d), k=k)



Permutation = list[int] # the element i (from interval 0 to len(Permutation) - 1) is permutated to Permutation[i]

def create_random_permutation(length: int) -> Permutation:
    """
    Creates a random permutation of length indices using the Fisher-Yates shuffle algorithm
     (https://en.wikipedia.org/wiki/Fisher%E2%80%93Yates_shuffle)

    :param length: number of permutated indexes (i.e. number from 0 to length - 1 are permutated)
    :return: list defining the permutation (see Permutation type definition)
    """
    indices = [i for i in range(length)]
    for i in range(len(indices) - 1, 0, -1):
        j = randint(0, i)
        indices[i], indices[j] = indices[j], indices[i]
    return indices


def binary_entropy(p: float) -> float:
    assert 0 <= p <= 1
    if p in {0.0, 1.0}:
        return 0.0
    return float(-p * log2(p) - (1 - p) * log2(1 - p))


def binary_entropy_inv(h: float, tol: float = 1e-12) -> float:
    assert 0 <= h <= 1
    assert tol >= 0
    if h in {0.0, 1.0}:
        return 0.5 * h
    low, high = 0.0, 0.5
    while high - low > tol:
        mid = (low + high) / 2
        if not low < mid < high:  # Float precision reached
            break
        if binary_entropy(mid) < h:
            low = mid

        else:
            high = mid
    return (low + high) / 2


def binom_general(n: float, r: float) -> float:
    return gamma(n + 1) / (
            gamma(r + 1) * gamma(n - r + 1)
    )



def select_two_points(vectors: list[FloatVector]) -> tuple[FloatVector, FloatVector]:
    selected = sample(range(len(vectors)), k=2)
    return vectors[selected[0]], vectors[selected[1]]

def bool_raw(string: str) -> bool:
    if string.lower() == "true" or string.lower() == "t":
        return True
    elif string.lower() == "false" or string.lower() == "f":
        return False
    raise ValueError("Invalid boolean value in setup file")

