from binary.algorithms.bcp import BinaryBCP
from binary.algorithms.rcp_lsh.rcp import RandomCoordinateProjection
from common.vectors.binary_vector import BinaryVector, BinaryVectorPair
from common.hash_result import HashResult

HashTable = dict[HashResult, list[BinaryVector]]
Index = list[tuple[RandomCoordinateProjection, HashTable]]

class RCP_LSH(BinaryBCP):
    NAME = "RCP_LSH"
    def __init__(self, L: list[BinaryVector], R: list[BinaryVector] ,radius: int, k: int):
        """
        :param L: the first searched set of binary vectors
        :param R: the second searched set of binary vectors
        :param radius: the searched radius
        :param k: number of (randomly) projected coordinates /size of the hash function
        """
        super().__init__(L, R, radius, self.NAME)
        self.k = k
        self.dim = len(L[0])

    def run(self) -> BinaryVectorPair:
        """
        Perform the rBCP over the sets L,R using Random Coordinate Projection as the LSH algorithm.
        :return: any vector pair u from L, v from R with distance <= radius if it exists, None otherwise
        """
        res = None
        while res is None:
            projection = RandomCoordinateProjection.sample(self.dim, self.k)
            l_table = RCP_LSH._build_hash_table(self.L, projection)
            r_table = RCP_LSH._build_hash_table(self.R, projection)
            for hsh, bucket in l_table.items():
                if hsh in r_table:
                    res = self._final_exhaustive_search(bucket, r_table[hsh])
                    if res is not None:
                        break
        return res

    # HELPER METHODS
    @classmethod
    def _build_hash_table(cls, P: list[BinaryVector], projection: RandomCoordinateProjection) ->  HashTable:
        """
        Build a hash table upon the vectors in P using a randomly selected RCP

        :param P: the indexed set of vectors
        :return: tuple (projection, hash table build upon V using RCP defined by projection)
        """
        table = {}
        for v in P:
            hsh = projection.hash(v)
            if hsh in table:
                table[hsh].append(v)
            else:
                table[hsh] = [v]
        return table

    def _final_exhaustive_search(self, L: list[BinaryVector], R: list[BinaryVector]) -> BinaryVectorPair | None:
        """
        The exhaustive search implementation for the "small instance" with candidate set
        """
        for u in L:
            for v in R:
                dist = u.hamming_distance(v)
                self.compares += 1
                if dist <= self.radius:
                    return u, v
        return None



