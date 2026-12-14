from random import sample

from common.vectors.float_vector import FloatVector

Centroid = FloatVector
Cluster = list[FloatVector]

class KMeans:
    @classmethod
    def clusters(cls, P: list[FloatVector], K: int) -> list[tuple[Centroid, Cluster]]:
        centroids = cls._init_centroids(P, K)
        converged = False
        while not converged:
            clusters = cls.assign_to_clusters(P, centroids, K)
            new_centroids = cls._recalculate_centroids(clusters)
            if new_centroids == centroids:
                converged = True
            centroids = new_centroids
        return [(centroids[i], clusters[i]) for i in range(K)]

    @classmethod
    def _recalculate_centroids(cls, clusters: list[list[FloatVector]]) -> list[FloatVector]:
        centroids = []
        for cluster in clusters:
            centroids.append(cls.centroid(cluster))
        return centroids

    @classmethod
    def centroid(cls, cluster: list[FloatVector]) -> FloatVector:
        dim = len(cluster[0])
        centroid = [0.0 for _ in range(dim)]
        for v in cluster:
            for i in range(dim):
                centroid[i] += v[i]
        for i in range(dim):
            centroid[i] = centroid[i] / len(cluster)
        return FloatVector(centroid)

    @classmethod
    def assign_to_clusters(cls, P: list[FloatVector], centroids: list[FloatVector], K: int) -> list[list[FloatVector]]:
        clusters = [[] for _ in range(K)]
        for v in P:
            clusters[cls.closest_centroid(v, centroids)].append(v)
        return clusters


    @classmethod
    def closest_centroid(cls, v: FloatVector, centroids: list[FloatVector]) -> int:
        best = 0
        best_dist = v.euclidean_distance(centroids[0])
        for i in range(1, len(centroids)):
            dist = v.euclidean_distance(centroids[i])
            if dist < best_dist:
                best_dist = dist
                best = i
        return best

    @classmethod
    def _init_centroids(cls, P: list[FloatVector], K: int) -> list[FloatVector]:
        """
        using Forgy partition
        :param P:
        :param K:
        :return:
        """
        return [P[i] for i in sample(range(len(P)), k=K)]


