from binary.experiments.builders.bcp_builder import BCPBuilder
from common.test_setup import TestSetup


class BCPTestSetup(TestSetup):
    def __init__(self, dim: int, size: int, dist: int, count_tc: int, memory_unit: str, memory_tc: int,
                 builders: list[BCPBuilder]) -> None:
        super().__init__(
            dim=dim,
            dist=dist,
            size=size,
            count_tc=count_tc,
            memory_tc=memory_tc,
            memory_unit=memory_unit
        )
        self.dist = dist
        self.builders = builders




