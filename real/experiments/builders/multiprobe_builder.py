from real.algorithms.lsh.multiprobe.multiprobe import MultiProbe
from real.algorithms.nearest_neighbor import NearestNeighbor
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class MultiProbeBuilder(NNBuilder):
    def __init__(self, count_tables: int, ampl_len: int, probes: int, w: float) -> None:
        super().__init__("multiprobe_lsh")
        self.count_tables = count_tables
        self.ampl_len = ampl_len
        self.probes = probes
        self.w = w

    def build(self, P: list[FloatVector]) -> MultiProbe:
        return MultiProbe(
            P=P,
            count_tables=self.count_tables,
            ampl_len=self.ampl_len,
            probes=self.probes,
            w=self.w
        )

    def params(self) -> str:
        return f"tables_{self.count_tables}_k_{self.ampl_len}_probes_{self.probes}_w_{self.w}"

