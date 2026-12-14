from binary.algorithms.exhaustive_search.exhaustive_search import ExhaustiveSearchBCP
from binary.experiments.builders.bcp_builder import BCPBuilder

from common.vectors.binary_vector import BinaryVector


class ExhaustiveBuilder(BCPBuilder):
    def __init__(self, radius: int):
        super().__init__(radius, ExhaustiveSearchBCP.NAME)

    def build(self, L: list[BinaryVector], R: list[BinaryVector]) -> ExhaustiveSearchBCP:
        return ExhaustiveSearchBCP(L, R, self.radius)

    def params(self) -> str:
        return "none"