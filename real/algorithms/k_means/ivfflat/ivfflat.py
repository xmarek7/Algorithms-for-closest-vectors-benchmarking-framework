from common.queue import MinQueue
from real.algorithms.k_means.kmeans import KMeans
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector


class IVFFlat(NearestNeighbor):
    def __init__(self, P: list[FloatVector], num_clusters: int, search_clusters: int) -> None:
        super().__init__(P)
        self.tree_degree = num_clusters
        self.search_closest = search_clusters
        self.clusters = KMeans.clusters(P, self.tree_degree)


    def query(self, q: FloatVector) -> FloatVector:
        distances: MinQueue[list[FloatVector]] = MinQueue()
        for i in range(self.tree_degree):
            centroid, cluster = self.clusters[i]
            distances.push(centroid.euclidean_distance(q), cluster)

        cluster = distances.pop()
        best, best_dist = self._linear_scan(cluster, q)

        # no candidates union needed because no duplicates will happen
        for _ in range(1, self.search_closest):
            cluster = distances.pop()
            a, a_dist = self._linear_scan(cluster, q)
            if a_dist < best_dist:
                best, best_dist = a, a_dist

        return best

