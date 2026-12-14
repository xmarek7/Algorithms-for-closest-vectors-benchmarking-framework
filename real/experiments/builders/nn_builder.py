from common.vectors.float_vector import FloatVector
from real.algorithms.nearest_neighbor import NearestNeighbor

Key = tuple[str, str]

class NNBuilder:
    def __init__(self, name: str) -> None:
        self.name = name

    def build(self, P: list[FloatVector]) -> NearestNeighbor:
        raise NotImplementedError("This method is only abstract")


    def params(self) -> str:
        raise NotImplementedError("This method is only abstract")

    def key(self) -> Key:
        return (self.name, self.params())