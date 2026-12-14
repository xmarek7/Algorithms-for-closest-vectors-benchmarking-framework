from itertools import combinations

from common.hash_result import HashResult


class NeighborsList:
    @classmethod
    def in_radius(cls, hsh: HashResult, radius: int) -> list[HashResult]:
        dim = len(hsh.values)
        assert radius <= dim
        to_flip: list[list[int]] = [list(c) for k in range(radius + 1) for c in combinations(range(dim), k)]
        return [HashResult(cls._flip_bits(hsh.values, x)) for x in to_flip]

    @classmethod
    def _flip_bits(self, string: list[int], to_flip: list[int]) -> list[int]:
        string = string.copy()
        for i in to_flip:
            string[i] = (string[i] + 1) % 2
        return string

