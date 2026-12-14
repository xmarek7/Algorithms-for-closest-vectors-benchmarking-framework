from common.vectors.binary_vector import BinaryVector, BinaryVectorPair


class BinaryBCP():
    def __init__(self, L: list[BinaryVector], R: list[BinaryVector], radius: int, name: str):
        """
        :param L: the first searched set of binary vectors
        :param R: the second searched set of binary vectors
        :param radius: the searched radius
        """
        self.L = L
        self.R = R
        self.radius = radius
        self.dim = len(L[0])
        self.name = name
        self.compares = 0


    def run(self) -> BinaryVectorPair:
        raise NotImplementedError("abstract method")

