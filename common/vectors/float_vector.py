from math import sqrt
from random import uniform, gauss, randint



from common.vectors.vector import Vector

type Normal = "FloatVector"
type Midpoint = "FloatVector"
Hyperplane = tuple[Normal, Midpoint]
FloatVectorPair = tuple["FloatVector", "FloatVector"]

class FloatVector(Vector):
    def __init__(self, values: list[float], id: int | None = None) -> None:
        super().__init__(id)
        self.values = values

    def dot_product(self, other: "FloatVector") -> float:
        assert len(self) == len(other)
        product = 0
        for i in range(len(self)):
            product += self[i] * other[i]
        return product

    def euclidean_distance(self, other: "FloatVector") -> float:
        assert len(self) == len(other)
        dist = 0
        for i in range(len(self)):
            dist += (self[i] - other[i]) ** 2
        return sqrt(dist)


    def hyperplane_margin(self, hyperplane: Hyperplane) -> float:
        normal, midpoint = hyperplane
        return (self - midpoint).dot_product(normal) / self.norm()

    def norm(self) -> float:
        norm_ = 0
        for i in range(len(self)):
            norm_ += self[i] ** 2
        return sqrt(norm_)

    def normalized(self) -> "FloatVector":
        norm_ = self.norm()
        return FloatVector(
            [self[i] / norm_ for i in range(len(self))]
        )


    @classmethod
    def midpoint(cls, u: "FloatVector", v: "FloatVector") -> "FloatVector":
        assert len(u) == len(v)
        mid = u + v
        for i in range(len(u)):
            mid.values[i] /= 2
        return mid

    @classmethod
    def separating_hyperplane(cls, u: "FloatVector", v: "FloatVector") -> Hyperplane:
        normal = u - v
        midpoint = FloatVector.midpoint(u, v)
        return normal, midpoint
    ##########################
    # Random  Vector Generation
    #########################

    @classmethod
    def random_vector_from_uniform(cls, dim: int, min_val: float, max_val: float, index: int | None = None) -> "FloatVector":
        assert min_val < max_val
        return FloatVector([uniform(min_val, max_val) for _ in range(dim)], index)


    @classmethod
    def random_vector_from_gauss(cls, dim: int, index: int | None = None) -> "FloatVector":
        return FloatVector([gauss() for _ in range(dim)], index)

    @classmethod
    def random_int_vector_uniform(cls, dim: int, min_val: int, max_val: int, index: int | None = None) -> "FloatVector":
        vals = [float(randint(min_val, max_val)) for _ in range(dim)]
        return FloatVector(vals, index)

    def is_bounded(self, min_val: float, max_val: float) -> bool:
        for val in self.values:
            if val < min_val or val > max_val:
                return False
        return True

    @classmethod
    def from_str(cls, string: str, index: int |None = None) -> "FloatVector":
        return FloatVector([float(coord) for coord in string[1:-1].split(",")], index)  # 1:-1 because of parentheses

    def copy(self) -> FloatVector:
        return FloatVector(self.values.copy())
    ###############################
    # special methods
    ###############################

    def __len__(self) -> int:
        return len(self.values)

    def __getitem__(self, index: int) -> float:
        return self.values[index]

    def __add__(self, other: "FloatVector") -> "FloatVector":
        assert len(self) == len(other)
        return FloatVector([self[i] + other[i] for i in range(len(self))])

    def __sub__(self, other: "FloatVector") -> "FloatVector":
        assert len(self) == len(other)
        return FloatVector([self[i] - other[i] for i in range(len(self))])

    def __str__(self) -> str:
        return "(" + ", ".join(map(str, self.values)) + ")"

    def __eq__(self, other) -> bool:
        """takes into account only the vectors values, not id"""
        assert isinstance(other, FloatVector) and len(self) == len(other)
        return self.values == other.values

