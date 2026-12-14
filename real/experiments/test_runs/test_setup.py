from common.test_setup import TestSetup
from real.experiments.builders.nn_builder import NNBuilder


class NNTestSetup(TestSetup):
    def __init__(self, dim: int, size: int, test_dist: int, dist_margin: float, min_val: int, max_val: int,
                 n_queries: int, count_tc: int, memory_tc: int, memory_unit: str, builders: list[NNBuilder]) -> None:
        super().__init__(
            dim=dim,
            size=size,
            dist=test_dist,
            count_tc=count_tc,
            memory_tc=memory_tc,
            memory_unit=memory_unit
        )
        self.dist_margin = dist_margin
        self.min_val = min_val
        self.max_val = max_val
        self.n_queries = n_queries
        self.builders = builders
