from bisect import bisect_left
from enum import Enum
from math import ceil, log2, inf

from real.algorithms.lsh.ls_list.z_order import ZOrderCalculator, ZOrder
from real.algorithms.lsh.lsh_functions.p_stable import AmplifiedPStableProjection, PStableProjection
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.queue import MaxQueue
from common.vectors.float_vector import FloatVector

class SearchDirection(Enum):
    DOWN = 0
    UP = 1



class LSFlatList(NearestNeighbor):
    def __init__(self, P: list[FloatVector], list_count: int, subspace_dim: int, w: int, search_candidates: int, smallest_coord: int, largest_coord: int) -> None:
        """
        Inspired by the LSB-Forest algorithm from paper
        Efficient and Accurate Nearest Neighbor and Closest Pair Search in High-Dimensional Space

        We do not use B-Tree (that is focused on the disk operations) and use a simple list instead
        :param P:
        :param list_count: count of created lists
        :param subspace_dim: length of the amplified projection
        """
        assert list_count >= 1
        super().__init__(P)
        self.list_count = list_count
        self.subspace_dim = subspace_dim
        self.largest_coord = largest_coord
        self.smallest_coord = smallest_coord
        self.search_candidates = search_candidates
        self.w = w

        dim = len(P[0])
        self.f = ceil(log2(dim) + log2(largest_coord))
        self.projection_shift = (2 ** self.f) * w
        self.proj_fs = [AmplifiedPStableProjection.sample(dim, self.subspace_dim, self.projection_shift) for _ in range(self.list_count)]

        self.z_orders: list[list[int]] = []
        self.vectors: list[list[list[FloatVector]]] = []
        self.z_order_calcs: list[ZOrderCalculator] = []

        for list_i in range(self.list_count):
            self._init_list(list_i)

    def _init_list(self, list_i: int) -> None:
        """
        Creates a single LS list index
        :param list_i: index of the created list to use (in self.proj)
        """
        lower_bound, upper_bound = self._space_extremes(self.proj_fs[list_i])
        axis_length_U, cell_count_u = self._select_hypergrid(upper_bound - lower_bound)
        zorder_calc = ZOrderCalculator(self.w, cell_count_u, lower_bound, self.subspace_dim)
        self.z_order_calcs.append(zorder_calc)

        vals_list, vectors_list = LSFlatList._create_list(self._project_and_bucket(list_i))
        self.z_orders.append(vals_list)
        self.vectors.append(vectors_list)


    def _space_extremes(self, projection: AmplifiedPStableProjection) -> tuple[float, float]:
        """
        Finds the hypercube bounding the projection space defined by projection
        :param projection: the projection function defining the space
        :return: first item is minimum, second is maximum
        """
        max_val = -inf
        min_val = inf
        for i in range(len(projection)):
            proj_min, proj_max = self._axis_extremes(projection[i])
            if proj_min < min_val:
                min_val = proj_min
            if proj_max > max_val:
                max_val = proj_max
        return min_val, max_val

    def _axis_extremes(self, proj: PStableProjection) -> tuple[float, float]:
        """
        Finds the lowest and highest possible projection value (i.e. bounding line strip)
        :param proj: the checked projection
        :return: first item is minimum, second is maximum
        """
        proj_min = 0
        proj_max = 0
        for i in range(len(proj.a)):
            max_a = self.largest_coord * proj.a[i]
            min_a = self.smallest_coord * proj.a[i]
            proj_max += max(max_a, min_a)
            proj_min += min(max_a, min_a)
        return proj_min + proj.b, proj_max + proj.b

    def _select_hypergrid(self, axis_length: float) -> tuple[float, int]:
        """
        Selects the axis size U of the hypergrid. U is selected so that U/w is a power of two
        :param axis_length: actual edge length of the bounding hypercube
        """
        cell_count_u = 2 ** ceil(log2(axis_length / self.w))
        axis_size_U = cell_count_u * self.w
        return axis_size_U, cell_count_u


    def _project_and_bucket(self, list_i: int) -> dict[ZOrder, list[FloatVector]]:
        """
        For each point in P: project, calculate its Z-order, group it with other vector with the
        same Z-Order
        :param list_i: index of the list we are building (also defined the projection and z_order_calc)
        :return: dict, key is zorder, value is list of vectors having this zorder
        """
        bucketed = {}
        proj = self.proj_fs[list_i]
        z_order_calc = self.z_order_calcs[list_i]
        for v in self.P:
            projection = proj.project(v)
            z_order = z_order_calc.z_order(projection)
            if z_order in bucketed:
                bucketed[z_order].append(v)
            else:
                bucketed[z_order] = [v]
        return bucketed

    @classmethod
    def _create_list(cls, bucketed: dict[int, list[FloatVector]]) -> tuple[list[int], list[list[FloatVector]]]:
        """
        Creates the actual LSList from the bucketed vectors
        :param bucketed: key is z_order, value is list of vectors having this z_order
        :return: sorted list of z_orders, corresponding lists of vectors
        """
        z_orders = []
        for z_order in bucketed.keys():
            z_orders.append(z_order)
        z_orders.sort()

        vectors = [bucketed[z_order] for z_order in z_orders]
        return z_orders, vectors


    #############
    # query part
    ############


    def query(self, q: FloatVector) -> FloatVector:
        """
        Implements the query with priority queue. The priority is the llcp of the query and the searched z_order
        The queue runs over all LSLists at the same time
        :param q: the searched vector
        :return: the (approximate) NN
        """
        q_z_orders = [self.z_order_calcs[list_i].z_order(self.proj_fs[list_i].project(q))
                      for list_i in range(self.list_count)]

        queue: MaxQueue[tuple[int, int, SearchDirection]] = MaxQueue()
        for list_i in range(self.list_count):
            q_z_order = q_z_orders[list_i]
            i = min(len(self.z_orders[list_i]) - 1, bisect_left(self.z_orders[list_i], q_z_order))
            queue.push(self.z_order_calcs[list_i].llcp(q_z_order, self.z_orders[list_i][i]), (list_i, i, SearchDirection.UP))
            if i > 0:
                queue.push(self.z_order_calcs[list_i].llcp(q_z_order, self.z_orders[list_i][i - 1]), (list_i, i - 1, SearchDirection.DOWN))

        candidates: list[list[FloatVector]] = []
        while len(candidates) < self.search_candidates and len(queue) > 0:
            list_i, i, direction = queue.pop()
            q_z_order = q_z_orders[list_i]
            candidates.append(self.vectors[list_i][i])

            if direction == SearchDirection.DOWN and i > 0:
                queue.push(self.z_order_calcs[list_i].llcp(q_z_order, self.z_orders[list_i][i - 1]), (list_i, i - 1, SearchDirection.DOWN))
            if direction == SearchDirection.UP and i < len(self.vectors[list_i]) - 1:
                queue.push(self.z_order_calcs[list_i].llcp(q_z_order, self.z_orders[list_i][i + 1]), (list_i, i + 1, SearchDirection.DOWN))

        a, _ = self._linear_scan(self.candidate_union(candidates), q)
        return a







































