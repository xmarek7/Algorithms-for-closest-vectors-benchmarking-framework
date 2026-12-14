from math import floor

from binary.algorithms.bcp import BinaryBCP
from binary.algorithms.multi_index_hashing.neighbors_list import NeighborsList
from common.hash_result import HashResult
from common.vectors.binary_vector import BinaryVector, BinaryVectorPair

HashTable = dict[HashResult, list[BinaryVector]]

class MultiIndexHashing(BinaryBCP):
    NAME = "multi_index_hash"
    def __init__(self, L: list[BinaryVector], R: list[BinaryVector], radius: int, substr_len: int) -> None:
        super().__init__(L, R, radius, self.NAME)
        self.substr_count = len(L[0]) // substr_len
        self.substr_len = substr_len
        self.dim = len(L[0])
        self.bounds = self._bounds(self.dim, self.substr_count)
        self.substr_radius = floor(self.radius / self.substr_count)
        self.a = self.radius - self.substr_count * self.substr_radius


    @classmethod
    def _bounds(cls, dim: int, count: int) -> list[tuple[int, int]]:
        bounds = []
        base, extra = divmod(dim, count)
        start = 0
        for j in range(count):
            length = base + (1 if j < extra else 0)
            bounds.append((start, start + length - 1))
            start += length
        return bounds


    def run(self) -> BinaryVectorPair:
        for j in range(self.substr_count):
            if j < self.a + 1:
                radius = self.substr_radius
            else:
                radius = self.substr_radius - 1

            L_table = self._hash_table(self.L, j)
            R_table = self._hash_table(self.R, j)
            res = self._lookup(L_table, R_table, radius)
            if res is not None:
                return res
        assert False

    def _lookup(self, L: HashTable, R: HashTable, radius: int) -> BinaryVectorPair | None:
        for hsh_val, vectors in L.items():
            look_at = NeighborsList.in_radius(hsh_val, radius)
            for neighbor in look_at:
                res = self._linear_scan(vectors, R.get(neighbor, []))
                if res is not None:
                    return res
        return None

    def _hash_table(self, P: list[BinaryVector], j: int) -> HashTable:
        table = {}
        bounds = self.bounds[j]
        for v in P:
            hsh = MultiIndexHashing._hash_vector(v, bounds)
            if hsh not in table:
                table[hsh] = [v]
            else:
                table[hsh].append(v)
        return HashTable(table)

    def _linear_scan(self, L: list[BinaryVector], R: list[BinaryVector]) -> BinaryVectorPair | None:
        for v in L:
            for u in R:
                self.compares += 1
                if v.hamming_distance(u) <= self.radius:
                    return v,u
        return None

    @classmethod
    def _hash_vector(cls, v: BinaryVector, bounds: tuple[int, int]) -> HashResult:
        low, high = bounds
        return HashResult(v.subblock(low, high).values)



