from real.algorithms.k_means.kmeans import Centroid
from common.vectors.float_vector import FloatVector




class TreeNode:
    def __init__(self) -> None:
        raise NotImplementedError("abstract method")

class LeafNode(TreeNode):
    def __init__(self, cluster: list[FloatVector]) -> None:
        self.cluster = cluster

class InnerNode(TreeNode):
    def __init__(self, children: list[tuple[Centroid, TreeNode]]) -> None:
        self.children = children


    def select_next(self, q: FloatVector) -> tuple[int, TreeNode]:
        centroid, child = self.children[0]
        best = child
        best_dist = q.euclidean_distance(centroid)
        best_i = 0

        for i in range(1, len(self.children)):
            centroid, child = self.children[i]
            dist = q.euclidean_distance(centroid)
            if dist < best_dist:
                best_dist = dist
                best = child
                best_i = i

        return i, child


