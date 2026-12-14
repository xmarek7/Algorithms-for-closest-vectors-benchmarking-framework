from real.algorithms.hnswg.hnswg import HNSWG
from common.vectors.float_vector import FloatVector
from real.experiments.builders.nn_builder import NNBuilder


class HNSWGBuilder(NNBuilder):
    def __init__(self, M: int, ef: int, efConstruction: int) -> None:
        super().__init__("HNSWG")
        self.M = M
        self.ef = ef
        self.efConstruction = efConstruction


    def build(self, P: list[FloatVector]) -> HNSWG:
        return HNSWG(
            P=P,
            M=self.M,
            ef=self.ef,
            efConstruction=self.efConstruction
        )

    def params(self) -> str:
        return f"M_{self.M}_ef_{self.ef}_ef_con_{self.efConstruction}"
        
        