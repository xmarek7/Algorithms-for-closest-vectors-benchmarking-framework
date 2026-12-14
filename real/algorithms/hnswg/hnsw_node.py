from common.queue import MaxQueue
from common.vectors.float_vector import FloatVector


class HNSWNode:
    def __init__(self, element: FloatVector, neighbors: list["HNSWNode"], id_: int) -> None:
        self.element = element
        self.neighbors = neighbors
        self.lower = None
        self.id = id_

    def distance(self, other: "HNSWNode") -> float:
        return self.element.euclidean_distance(other.element)


    def set_lower(self, lower: "HNSWNode") -> None:
        self.lower = lower


    def shrink_connections(self, m_max: int) -> None:
        self.neighbors = self.select_neighbors_simple(self.neighbors, m_max)



    def select_neighbors_simple(self, candidates: list["HNSWNode"], m_max: int) -> list["HNSWNode"]:
        if len(candidates) <= m_max:
            return candidates.copy()
        closest = MaxQueue()
        for candidate in candidates:
            assert isinstance(candidate, HNSWNode)
            dist = self.distance(candidate)
            closest.push(dist, candidate)
            if len(closest) > m_max:
                closest.pop()
        return closest.items()


    def connect(self, neighbors: list["HNSWNode"]) -> None:
        for neighbor in neighbors:
            neighbor.neighbors.append(self)
            self.neighbors.append(neighbor)
