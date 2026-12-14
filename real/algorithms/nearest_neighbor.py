from common.vectors.float_vector import FloatVector


class NearestNeighbor:
    """
    preprocess is part of query
    """
    def __init__(self, P: list[FloatVector]):
        self.P = P
        self.compares = 0

    def query(self, q: FloatVector) -> None | FloatVector:
        raise NotImplementedError("This methods is only abstract")

    def _linear_scan(self, P: list[FloatVector], q: FloatVector) -> tuple[FloatVector, float]:
        best = P[0]
        best_dist = q.euclidean_distance(best)
        for i in range(1, len(P)):
            dist = q.euclidean_distance(P[i])
            self.compares += 1
            if dist < best_dist:
                best = P[i]
                best_dist = dist

        return best, best_dist

    def candidate_union(self, candidates: list[list[FloatVector]]) -> list[FloatVector]:
        """
        Since we traverse several trees at once, we expect the same vector to be in the candidate leaf in several
        trees, causing duplicates in the candidates set. This squashes the leaves together, so that we only
        compute the distance q, v only once for every  vector in candidates
        :param candidates: selected lists of candidates
        :return:
        """
        union = set()
        for cands in candidates:
            for vector in cands:
                union.add(vector.id)

        return [self.P[i] for i in union]

    def get_compares_and_reset(self) -> int:
        comps = self.compares
        self.compares = 0
        return comps


