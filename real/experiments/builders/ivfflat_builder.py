from real.algorithms.k_means.ivfflat.ivfflat import IVFFlat
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class IVFFlatBuilder(NNBuilder):
    def __init__(self, num_clusters: int, search_clusters: int) -> None:
        super().__init__("IVFFlat")
        self.num_clusters = num_clusters
        self.search_clusters = search_clusters

    def build(self, P: list[FloatVector]) -> IVFFlat:
        return IVFFlat(
            P=P,
            num_clusters=self.num_clusters,
            search_clusters=self.search_clusters,
        )

    def params(self) -> str:
        return f"clusters_{self.num_clusters}_probes_{self.search_clusters}"

