from real.algorithms.k_means.k_means_tree.hk_means_tree import HierarchicalKMeansTree
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class HKMeansTreeBuilder(NNBuilder):
    def __init__(self, tree_degree: int, leaf_size: int, search_leaves: int) -> None:
        super().__init__("hk_means_tree")
        self.tree_degree = tree_degree
        self.leaf_size = leaf_size
        self.search_leaves = search_leaves

    def build(self, P: list[FloatVector]) -> HierarchicalKMeansTree:
        return HierarchicalKMeansTree(
            P=P,
            tree_degree=self.tree_degree,
            leaf_size=self.leaf_size,
            search_leaves=self.search_leaves
        )

    def params(self) -> str:
        return f"degree_{self.tree_degree}_leaf_size_{self.leaf_size}_probes_{self.search_leaves}"