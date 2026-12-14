from enum import Enum
from random import randint

from common.utils import select_two_points
from common.vectors.float_vector import FloatVector, Hyperplane

from typing import TypeAlias

MAX_ITERATIONS = 200
# copying the annoys value


class SearchDirection(Enum):
    LEFT = 0
    RIGHT = 1


class InnerNode:
    def __init__(self, separator: Hyperplane, left: "Node", right: "Node") -> None:
        self.separator = separator
        self.left = left
        self.right = right

class LeafNode:
    def __init__(self, stored: list[FloatVector]) -> None:
        self.stored = stored

Node: TypeAlias = InnerNode | LeafNode


class AnnoyTree:
    def __init__(self, P: list[FloatVector], max_leaf_size: int) -> None:
        self.root = AnnoyTree._build_rec(P, max_leaf_size)

    def search_leaf(self, q) -> list[FloatVector]:
        return AnnoyTree._search_subtree(self.root, q)


    # tree building
    @classmethod
    def _build_rec(cls, vectors: list[FloatVector], max_leaf_size: int) -> Node:
        if len(vectors) <= max_leaf_size:
            return LeafNode(vectors)

        #separator = AnnoyTree._choose_separator(vectors)
        separator = cls._two_means_separator(vectors)
        left, right = AnnoyTree._separate_vectors(vectors, separator)

        return InnerNode(separator, cls._build_rec(left, max_leaf_size), cls._build_rec(right, max_leaf_size))


    # search methods
    @classmethod
    def _search_subtree(cls, node: Node, q: FloatVector) -> list[FloatVector]:
        if isinstance(node, LeafNode):
            return node.stored

        if cls._select_side(q, node.separator) == SearchDirection.LEFT:
            return cls._search_subtree(node.left, q)
        else:
            return cls._search_subtree(node.right, q)

    # helper methods
    @classmethod
    def _separate_vectors(cls, vectors: list[FloatVector], separator: Hyperplane) -> tuple[
        list[FloatVector], list[FloatVector]]:
        left = []
        right = []
        for vector in vectors:
            if cls._select_side(vector, separator) == SearchDirection.LEFT:
                left.append(vector)
            else:
                right.append(vector)
        return left, right

    @classmethod
    def _select_side(cls, v: FloatVector, separator: Hyperplane) -> SearchDirection:
        return cls.hyperplane_side(v.hyperplane_margin(separator))

    @classmethod
    def hyperplane_side(cls, margin: float) -> SearchDirection:
        if margin >= 0:
            return SearchDirection.RIGHT
        else:
            return SearchDirection.LEFT

    @classmethod
    def _choose_separator(cls, vectors: list[FloatVector]) -> Hyperplane:
        u, v = select_two_points(vectors)
        return FloatVector.separating_hyperplane(u, v)

    @classmethod
    def _two_means_separator(cls, vectors: list[FloatVector]) -> Hyperplane:
        """
        Following the two-means function from the original annoy
        """
        sel_p, sel_q = select_two_points(vectors)
        p, q = sel_p.copy(), sel_q.copy()
        p_count, q_count = 1, 1

        for _ in range(MAX_ITERATIONS):
            rand_v = vectors[randint(0, len(vectors) - 1)]
            dist_p = p_count * rand_v.euclidean_distance(p)
            dist_q = q_count * rand_v.euclidean_distance(q)

            if dist_p < dist_q:
                cls._move_point(p, p_count, rand_v)
                p_count += 1
            elif dist_q < dist_p:
                cls._move_point(q, q_count, rand_v)
                q_count += 1
            # ignore if equidistant

        return FloatVector.separating_hyperplane(p, q)

    @classmethod
    def _move_point(cls, p: FloatVector, p_count: int, v: FloatVector) -> None:
        for dim in range(len(p)):
            p.values[dim] = (p.values[dim] * p_count + v[dim]) / (p_count + 1)


