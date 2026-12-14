from real.algorithms.lsh.ls_list.ls_list import LSFlatList
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class LSListBuilder(NNBuilder):
    def __init__(self, list_count: int, subspace_dim: int, w: int, search_candidates: int, smallest_coord: int, largest_coord: int):
        super().__init__("ls_list_lsh")
        self.list_count = list_count
        self.subspace_dim = subspace_dim
        self.w = w
        self.search_candidates = search_candidates
        self.smallest_coord = smallest_coord
        self.largest_coord = largest_coord

    def build(self, P: list[FloatVector]) -> LSFlatList:
        return LSFlatList(
            P=P,
            list_count=self.list_count,
            subspace_dim=self.subspace_dim,
            w=self.w,
            search_candidates=self.search_candidates,
            smallest_coord=self.smallest_coord,
            largest_coord=self.largest_coord
        )

    def params(self) -> str:
        return f"lists_{self.list_count}_k_{self.subspace_dim}_w_{self.w}_probes_{self.search_candidates}"


