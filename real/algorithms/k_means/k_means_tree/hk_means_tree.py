from heapq import heappush, heappop

from common.queue import MinQueue
from real.algorithms.k_means.kmeans import KMeans
from real.algorithms.k_means.k_means_tree.clustering_tree import TreeNode, LeafNode, InnerNode
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector


class HierarchicalKMeansTree(NearestNeighbor):
    def __init__(self, P: list[FloatVector], tree_degree: int, leaf_size: int, search_leaves: int):
        super().__init__(P)
        assert leaf_size >= 1

        self.tree_degree = tree_degree
        self.max_leaf_size = leaf_size
        self.root = self.build_tree_rec(P)
        self.search_leaves = search_leaves


    def build_tree_rec(self, P: list[FloatVector]) -> TreeNode:
        if len(P) <= self.max_leaf_size:
            return LeafNode(P)

        clustered = KMeans.clusters(P, self.tree_degree)
        children = []

        for centroid, cluster in clustered:
            children.append((centroid, self.build_tree_rec(cluster)))
        return InnerNode(children)


    def query_simple(self, q: FloatVector) -> FloatVector:
        current = self.root
        while isinstance(current, InnerNode):
            _, current = current.select_next(q)

        assert isinstance(current, LeafNode)
        a, _ = self._linear_scan(current.cluster, q)
        return a


    def query(self, q: FloatVector) -> FloatVector:
        queue = MinQueue()
        queue.push(0, self.root) # 0 is placeholder only
        # queue = [QueueItem(0, self.root)]
        candidates = []
        while len(candidates) < self.search_leaves:
            current = queue.pop()
            candidates.append(self.traverse_with_queue(current, q, queue))

        return self.candidates_search(candidates, q)






    def traverse_with_queue(self, current: TreeNode, q: FloatVector, queue: MinQueue[TreeNode] ) -> list[FloatVector]:
        while isinstance(current, InnerNode):
            next_i, next = current.select_next(q)
            for i in range(self.tree_degree):
                if i == next_i:
                    continue
                centroid, child = current.children[i]
                queue.push(q.euclidean_distance(centroid), child)
               # heappush(queue, QueueItem(q.euclidean_distance(centroid), child))
            current = next
        assert isinstance(current, LeafNode)
        return current.cluster


    def candidates_search(self, candidates: list[list[FloatVector]], q: FloatVector) -> FloatVector:
        best = candidates[0][0]
        best_dist = q.euclidean_distance(best)
        for sublist in candidates:
            for cand in sublist:
                dist = cand.euclidean_distance(q)
                if dist < best_dist:
                    best_dist = dist
                    best = cand
        return best


class QueueItem:
    def __init__(self, value: float, item: TreeNode) -> None:
        self.value = value
        self.item = item

    def __lt__(self, other):
        return self.value < other.value

