from binary.algorithms.bcp import BinaryBCP
from common.vectors.binary_vector import BinaryVector

Key =  tuple[str, str]
class BCPBuilder:
    def __init__(self, radius: int, name: str):
        self.radius = radius
        self.name = name

    def build(self, L: list[BinaryVector], R: list[BinaryVector]) -> BinaryBCP:
        raise NotImplementedError("abstract method")

    def params(self) -> str:
        raise NotImplementedError("abstract method")

    def key(self) -> Key:
        return (self.name, self.params())