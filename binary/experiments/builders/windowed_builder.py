from binary.algorithms.windowed.windowed import WeightCriteria, WindowedRBCP, DEVIATION, EXACT, AT_MOST
from binary.experiments.builders.bcp_builder import BCPBuilder
from common.vectors.binary_vector import BinaryVector

CRITERIA_NAMES = {
    DEVIATION: "Deviation",
    EXACT: "Exact",
    AT_MOST: "At Most"
}

class WindowedBuilder(BCPBuilder):
    def __init__(self, radius: int, size_threshold: int, branch_factor: int, criteria: WeightCriteria, epsilon: None | int = None) -> None:
        super().__init__(radius, WindowedRBCP.NAME)
        if epsilon is not None and criteria != DEVIATION:
            raise ValueError("Windowed: Epsilon is an integer only when  WeightCriteria is DEVIATION")
        if epsilon is None and criteria == DEVIATION:
            raise ValueError("Windowed: for DEVIATION criteria, epsilon must be an integer")
        if epsilon is not None and epsilon <= 0:
            raise ValueError("Epsilon must be positive")
        self.size_threshold = size_threshold
        self.criteria = criteria
        self.epsilon = epsilon
        self.branch_factor = branch_factor


    def build(self, L: list[BinaryVector], R: list[BinaryVector]) -> WindowedRBCP:
        return WindowedRBCP(L, R, self.radius, self.size_threshold, self.branch_factor, self.criteria, self.epsilon)

    def params(self) -> str:
        if self.criteria != DEVIATION:
            return f"thresh_{self.size_threshold}_branch_fact_{self.branch_factor}_crit_{CRITERIA_NAMES[self.criteria]}"
        else:
            return f"thresh_{self.size_threshold}_branch_fact_{self.branch_factor}_crit_{CRITERIA_NAMES[self.criteria]}_eps_{self.epsilon}"