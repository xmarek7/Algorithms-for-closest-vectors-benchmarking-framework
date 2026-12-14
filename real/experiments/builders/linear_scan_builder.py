from common.vectors.float_vector import FloatVector
from real.algorithms.linear_scan.linear_scan import LinearScan
from real.algorithms.nearest_neighbor import NearestNeighbor
from real.experiments.builders.nn_builder import NNBuilder


class LinearScanBuilder(NNBuilder):
    def __init__(self) -> None:
        super().__init__("linear_scan")

    def params(self) -> str:
        return "no_params"


    def build(self, P: list[FloatVector]) -> LinearScan:
        return LinearScan(P)

