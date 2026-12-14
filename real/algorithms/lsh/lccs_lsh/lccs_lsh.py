from real.algorithms.lsh.lccs_lsh.csa import CircularShiftArray
from real.algorithms.lsh.lsh_functions.p_stable import AmplifiedPStableLSH, HashResult
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector



class LCCS_LSH(NearestNeighbor):
    def __init__(self, P: list[FloatVector], string_len: int, w: int, search_strings: int):
        """

        :param P:
        :param string_len: length of the amplified hash
        :param w: width of the p-stable stripe
        :param search_strings: number of searched best strings
        """
        super().__init__(P)
        self.string_len = string_len
        self.search_strings = search_strings
        self.w = w
        self.hash_f = AmplifiedPStableLSH.sample(len(P[0]), self.string_len, self.w)
        self.csa = CircularShiftArray(self._build_hash_table())


    def _build_hash_table(self) -> list[HashResult]:
        self.table = {}
        hash_vals = set()
        for v in self.P:
            hash_val = self.hash_f.hash_val(v)
            hash_vals.add(hash_val)
            if hash_val not in self.table:
                self.table[hash_val] = [v]
            else:
                self.table[hash_val].append(v)
        return list(hash_vals)


    def query(self, q: FloatVector) -> FloatVector:
        hash_val = self.hash_f.hash_val(q)
        lccs = self.csa.search(hash_val, self.search_strings)
        strings = self.csa.indices_to_string(lccs)
        a, _ = self._linear_scan(self.string_to_candidates(strings), q)
        return a




    def string_to_candidates(self, strings: list[HashResult]) -> list[FloatVector]:
        candidates = []
        for string in strings:
            candidates.append(self.table[string])
        return self.candidate_union(candidates)
