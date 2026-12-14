from math import inf

from real.algorithms.annoy.annoy_tree import LeafNode, InnerNode, Node, SearchDirection
from real.algorithms.annoy.annoy_tree import AnnoyTree

from real.algorithms.nearest_neighbor import NearestNeighbor
from common.queue import MaxQueue
from common.vectors.float_vector import FloatVector




class Annoy(NearestNeighbor):
    """
    Based on: https://github.com/spotify/annoy
    """
    def __init__(self, P: list[FloatVector], tree_count: int, max_leaf_size: int, search_leaves: None | int = None) -> None:
        """

        :param P:
        :param tree_count:
        :param search_leaves: number of leaves for which the naive linear scan will be done,
        :param max_leaf_size: maximal number of vectors in a leaf node, set by default
         to 100 as suggested in the annoy presentation
        """
        super().__init__(P)
        self.trees = [
            AnnoyTree(P, max_leaf_size) for _ in range(tree_count)
        ]
        # default setting suggested by authors
        if search_leaves is not None:
            self.search_leaves = search_leaves
        else:
            self.search_leaves = tree_count

    def query_simple(self, q: FloatVector) -> FloatVector:
        """
        simple tree traversal strategy
        """
        candidates = []
        for tree in self.trees:
            candidates.append(tree.search_leaf(q))
        a, _ = self._linear_scan(self.candidate_union(candidates), q)
        return a


    def query(self, q: FloatVector) -> FloatVector:
        candidate_leaves = []
        queue = self._init_queue()


        while len(candidate_leaves) < self.search_leaves and len(queue) > 0:
            dist, node = queue.pop_val()

            if isinstance(node, LeafNode):
                candidate_leaves.append(node.stored)
            else:
                margin = q.hyperplane_margin(node.separator)
                if AnnoyTree.hyperplane_side(margin) == SearchDirection.RIGHT:
                    queue.push(min(dist, margin), node.right)
                    queue.push(min(dist, -margin), node.left)
                else:
                    queue.push(min(dist, margin), node.right)
                    queue.push(min(dist, -margin), node.left)


        nearest, _ = self._linear_scan(self.candidate_union(candidate_leaves), q)
        return nearest


    def _init_queue(self) -> MaxQueue[Node]:
        queue = MaxQueue()
        for tree in self.trees:
            assert isinstance(tree.root, InnerNode)
            queue.push(inf, tree.root)
        return queue


























