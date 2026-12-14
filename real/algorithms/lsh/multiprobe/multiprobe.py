from real.algorithms.lsh.lsh_functions.p_stable import AmplifiedPStableLSH
from real.algorithms.lsh.multiprobe.perturbation_calculator import PerturbationCalculator, PerturbationVector
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from common.hash_result import HashResult

HashTable = dict[HashResult, list[FloatVector]]


class MultiProbe(NearestNeighbor):
    """
    Based on paper: Multi-Probe LSH: Efficient Indexing for High-Dimensional Similarity Search

    """
    def __init__(self, P: list[FloatVector], count_tables: int, ampl_len: int, probes: int, w: float) -> None:
        """

        :param P: the searched point se
        :param count_tables: number of hash tables
        :param ampl_len: length of amplified hashes
        :param probes: number of probes
        """
        super().__init__(P)
        self.count_tables = count_tables
        self.ampl_len = ampl_len
        self.table_probes = probes
        self.w = w
        self.hash_tables: list[HashTable] = []
        self.hash_functions: list[AmplifiedPStableLSH] = []
        self._build()


    def query(self, q: FloatVector) -> None | FloatVector:
        candidates = []
        for i in range(self.count_tables):
            self._perturbated_search(q, i, candidates)
        union = self.candidate_union(candidates)
        if len(union) == 0:
            return None
        a, _ = self._linear_scan(union, q)
        return a



    def _perturbated_search(self, q: FloatVector, i: int, candidates: list[list[FloatVector]]) -> None:
        hash_f = self.hash_functions[i]
        hash_val = hash_f.hash_val(q)
        candidates.append(self.hash_tables[i].get(hash_val, []))

        for pv in PerturbationCalculator(q, hash_f, hash_val).perturbation_vectors(self.table_probes):
            candidates.append(
                self.hash_tables[i].get(self.perturbate_vector(pv, hash_val), [])
            )


    def no_mp_query(self, q: FloatVector) -> FloatVector:
        candidates = []
        for i in range(self.count_tables):
            hash_f = self.hash_functions[i]
            table = self.hash_tables[i]
            candidates.append(
                table.get(hash_f.hash_val(q), [])
            )

        a, _ = self._linear_scan(self.candidate_union(candidates), q)
        return a



    def _build(self) -> None:
        dim = len(self.P[0])
        for L_i in range(self.count_tables):
            hash_f = AmplifiedPStableLSH.sample(dim, self.ampl_len, self.w)
            self.hash_functions.append(hash_f)
            self.hash_tables.append(self._build_table(hash_f))



    def _build_table(self, hash_f: AmplifiedPStableLSH) -> HashTable:
        table = {}
        for v in self.P:
            hsh = hash_f.hash_val(v)
            if hsh not in table:
                table[hsh] = [v]
            else:
                table[hsh].append(v)
        return table


    @staticmethod
    def perturbate_vector(pv: PerturbationVector, hash_val: HashResult) -> "HashResult":
        assert len(hash_val) == len(pv)
        new_values = []
        for i in range(len(hash_val)):
            new_values.append(hash_val[i] + pv[i])
        return HashResult(new_values)

