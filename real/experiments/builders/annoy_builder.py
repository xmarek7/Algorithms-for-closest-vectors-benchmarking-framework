from real.algorithms.annoy.annoy import Annoy
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class AnnoyBuilder(NNBuilder):
    def __init__(self, tree_count: int, max_leaf_size: int, search_leaves: int | None):
        super().__init__("annoy")
        self.tree_count: int = tree_count
        self.max_leaf_size: int = max_leaf_size
        self.search_leaves: int | None = search_leaves


    def build(self, P: list[FloatVector]) -> Annoy:
        return Annoy(P=P,
                     tree_count=self.tree_count,
                     max_leaf_size=self.max_leaf_size,
                     search_leaves=self.search_leaves)

    def params(self) -> str:
        return f"trees_{self.tree_count}_leaf_size_{self.max_leaf_size}_probes_{self.search_leaves}"


