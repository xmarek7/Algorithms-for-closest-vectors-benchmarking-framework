from real.algorithms.lsh.lsh_functions.p_stable import AmplifiedPStableLSH, PStableLSH
from real.algorithms.lsh.multiprobe.perturbation_set import PerturbationSet
from common.queue import MinQueue
from common.vectors.float_vector import FloatVector
from common.hash_result import HashResult




Index = int
Delta = int
BoundaryDist = float
Perturbation = tuple[Index, Delta]

PerturbationVector = list[Delta]

Distances = list[tuple[BoundaryDist, Perturbation]]



class PerturbationCalculator:
    """
    uses the "simple" perturbation calculation as in algorithm 1
    """
    def __init__(self, q: FloatVector, hash_f: AmplifiedPStableLSH, hash_val: HashResult) -> None:
        self.q = q
        self.hash_f = hash_f
        self.hash_val = hash_val
        self.distances = []
        self._init_distances()


    def perturbation_vectors(self, T: int) -> list[PerturbationVector]:
        a_o = PerturbationSet([0], 0, 0)
        queue: MinQueue[PerturbationSet] = MinQueue()
        queue.push(0, a_o)
        out = []

        while len(out) < T and len(queue) > 0:
            curr = queue.pop()

            if curr.valid_indices(len(self.distances)):
                out.append(curr)
            shifted = curr.shift(len(self.distances))
            extended = curr.expand(len(self.distances))

            if shifted is not None:
                queue.push(self._set_score(shifted), shifted)

            if extended is not None:
                queue.push(self._set_score(extended), extended)
        return [self.translate_set_to_vector(ps) for ps in out]





    def translate_set_to_vector(self, set: PerturbationSet) -> PerturbationVector:
        vector = [0 for _ in range(len(self.hash_f))]
        for dist_i in set:
            _, (i, delta) = self.distances[dist_i]
            vector[i] = delta
        return vector



    def _set_score(self, perturbation_set: PerturbationSet) -> float:
        score = 0
        for dist_i in perturbation_set:
            _, pert = self.distances[dist_i]
            score += self._perturbation_score(pert)
        return score


    def _init_distances(self) -> None:
        for i in range(len(self.hash_f)):
            pert = (i, 1)
            self.distances.append((self._perturbation_score(pert), pert))
            pert = (i, -1)
            self.distances.append((self._perturbation_score(pert), pert))

        self.distances.sort()


    def _perturbation_score(self, pert: Perturbation) -> float:
        i, delta = pert
        return self._boundary_distance(self.q, self.hash_f[i], delta, self.hash_val[i])


    def _boundary_distance(self, q: FloatVector, hash_f: PStableLSH, delta: int, hsh_val: float) -> float:
        """
        Used in multiprobe, returns distance from the upper of lower projected line segment boundary
        :param q: the query vector
        :hash_f: the hash we calculate the boundary distance
        :param delta: -1 for lower boundary, 1 for upper boundary
        :param hsh_val: value the q was hashed to using hash_f, to prevent repeated computations
        :return:
        """
        if delta == -1:
            return hash_f.line_projection(q) - hsh_val * hash_f.w
        elif delta == 1:
            return hash_f.w - hash_f.line_projection(q) + hsh_val * hash_f.w
        assert False



