from common.vectors.float_vector import FloatVector
from real.algorithms.nearest_neighbor import NearestNeighbor


class LinearScan(NearestNeighbor):
    def __init__(self, P: list[FloatVector]) -> None:
        super().__init__(P)

    def query(self, q: FloatVector) -> FloatVector:
        a, _ = self._linear_scan(self.P, q)
        return a