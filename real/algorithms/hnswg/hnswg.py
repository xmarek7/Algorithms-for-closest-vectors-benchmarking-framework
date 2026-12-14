from math import floor, log
from random import uniform

from real.algorithms.hnswg.hnsw_node import HNSWNode
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.queue import MinQueue, MaxQueue
from common.vectors.float_vector import FloatVector



class HNSWG(NearestNeighbor):
    """
    Hierarchical Navigable Small World Graph ANN based on the paper Efficient and Robust Approximate Nearest
    Neighbor Search Using Hierarchical NavigableSmall World Graphs
    """
    def __init__(self, P: list[FloatVector], M: int, ef: int, efConstruction: int):
        super().__init__(P)
        assert efConstruction >= M

        self.M = M
        self.M_max = M
        self.M_max_0 = 2 * M
        self.efConstruction = efConstruction
        self.ef = ef  # dynamic candidate list size for query
        self.m_L = 1 / log(M)

        max_i, self.layers = self.select_layers()
        # + 1 because it is the index of the layer
        self.L = self.layers[max_i] + 1
        # used to give ids to nodes
        self.ids = [0 for _ in range(self.L)]
        # for each graph layer, stores all the nodes in the layer
        self.graph: list[list[HNSWNode]] = [[] for _ in range(self.L)]
        # will be used as the entry point for the query and construction, any node on the top layer can be used
        self.enter_point = self.init_graph(P[max_i])


        for i in range(len(P)):
            if i == max_i: # skip the node with maximum, it was already inserted as the basic node
                continue
            self.insert(P[i], self.layers[i])



    def init_graph(self, elem: FloatVector) -> HNSWNode:
        """
        Insert the first node in the graph, it is inserted into all layers of the graph
        """
        prev = None
        ep = None
        for layer in range(self.L - 1, -1, -1):
            node = self.create_node(elem, layer)
            if layer == self.L - 1:
                ep = node
            if prev is not None:
                prev.lower = node
            prev = node
        assert ep is not None
        return ep



    ##############
    # query
    #############
    def query(self, q: FloatVector) -> FloatVector:
        ep = self.enter_point
        for l_c in range(self.L - 1, 0, -1):
            current_nearest_W = self.search_layer(q, [ep], 1)
            assert len(current_nearest_W) == 1
            ep = current_nearest_W[0].lower
        current_nearest_W = self.search_layer(q, [ep], self.ef)
        a, _ = self._linear_scan([node.element for node in current_nearest_W], q)
        return a


    ######################
    # insert methods
    #####################
    def insert(self, q: FloatVector, insert_layer: int):
        ep = self.enter_point # highest layer
        assert ep is not None
        # we need to go to layer + 1 included, but python range...
        for l_c in range(self.L - 1, insert_layer + 1 - 1, - 1):
            assert ep is not None
            found_nearest_W = self.search_layer(q, [ep], 1)
            assert len(found_nearest_W) == 1 # should be so because "ef" argument
            ep = found_nearest_W[0].lower # it will be the entry point for the next layer

        previous = None
        for l_c in range(min(self.L - 1, insert_layer), -1, -1):
            new_node = self.create_node(q, l_c)
            # Connect the node from the upper layer to the current layer
            if previous is not None:
                previous.lower = new_node
            assert ep is not None
            found_nearest_W = self.search_layer(q, [ep], self.efConstruction)
            neighbors = new_node.select_neighbors_simple(found_nearest_W, self.M)
            new_node.connect(neighbors)
            for neighbor in neighbors:
                M_max = self.M_max_0 if l_c == 0 else self.M_max
                neighbor.shrink_connections(M_max)
            ep = found_nearest_W[0].lower
            previous = new_node


    def create_node(self, q: FloatVector, layer: int) -> HNSWNode:
        node = HNSWNode(q, [], self.ids[layer])
        self.ids[layer] += 1
        self.graph[layer].append(node)
        return node

    def random_layer(self) -> int:
        return floor(-log(uniform(0,1)) * self.m_L)

    def select_layers(self) -> tuple[int, list[int]]:
        """
        Returns the index of point with the highest layer (or one of them) and the list of selected layers
        """
        layers = [self.random_layer()]
        max_layer, max_i = layers[0], 0
        for i in range(1, len(self.P)):
            layer = self.random_layer()
            layers.append(layer)
            if layer > max_layer:
                max_layer = layer
                max_i = i

        return max_i, layers




    ######################
    # search layer methods
    #####################
    def search_layer(self, q: FloatVector, enter_points: list[HNSWNode], return_nearest_ef: int) -> list[HNSWNode]:
        """
        algorithm 2 from the paper

        :param q:
        :param enter_points:
        :param return_nearest_ef:
        :return:
        """
        visited: set[int] = HNSWG.init_visited(enter_points)
        found_nearest_W: MaxQueue[HNSWNode] = self.init_found_nearest_W(enter_points, q) # max queue
        candidates: MinQueue[HNSWNode] = self.init_candidate_queue(enter_points, q) # min queue
        while len(candidates) > 0:
            candidate = candidates.pop()
            furthest = found_nearest_W.view_top()
            if self.query_distance(candidate, q) > self.query_distance(furthest, q):
                break

            for elem in candidate.neighbors:
                if elem.id in visited:
                    continue
                visited.add(elem.id)
                furthest = found_nearest_W.view_top()

                elem_dist = self.query_distance(elem, q)
                if elem_dist < self.query_distance(furthest, q) or len(found_nearest_W) < return_nearest_ef:
                    candidates.push(elem_dist, elem)
                    found_nearest_W.push(elem_dist, elem)
                    if len(found_nearest_W) > return_nearest_ef:
                        found_nearest_W.pop()
        return found_nearest_W.items()



    def init_candidate_queue(self, candidates: list[HNSWNode], q: FloatVector) -> MinQueue[HNSWNode]:
        closest = MinQueue()
        for candidate in candidates:
            closest.push(self.query_distance(candidate, q), candidate)
        return closest


    @classmethod
    def init_visited(cls, enter_points: list[HNSWNode]) -> set[int]:
        visited = set()
        for ep in enter_points:
            visited.add(ep.id)
        return visited


    def init_found_nearest_W(self, enter_points: list[HNSWNode], q: FloatVector) -> MaxQueue[HNSWNode]:
        found_nearest_W = MaxQueue()
        for ep in enter_points:
            found_nearest_W.push(self.query_distance(ep, q), ep)
        return found_nearest_W


    def query_distance(self, node: HNSWNode, q: FloatVector) -> float:
        """
        Has to be here to track compares
        """
        self.compares += 1
        return q.euclidean_distance(node.element)




