from random import randint, getrandbits

from common.vectors.vector import Vector
from common.utils import Indices, Permutation

BinaryVectorPair = tuple["BinaryVector", "BinaryVector"]

class BinaryVector(Vector):
    def __init__(self, values: list[int], id: int | None = None) -> None:
        super().__init__(id)
        self.values = values

    def hamming_distance(self, other: "BinaryVector") -> int:
        assert len(self) == len(other)
        dist = 0
        for i in range(len(self)):
            if self[i] != other[i]:
                dist += 1
        return dist

    def hamming_weight(self) -> int:
        return sum(self.values)


    def subvector(self, indices: Indices ) -> "BinaryVector":
        """
        Expects indices, that generally have no structure
        :param indices:
        :return:
        """
        subv = []
        for index in indices:
            subv.append(self[index])
        return BinaryVector(subv)

    def subblock(self, start: int, end: int) -> "BinaryVector":
        """
         Equal to subvector with indices [start, start + 1, ... end]
        :param start:
        :param end:
        :return:
        """
        return BinaryVector(self.values[start:(end + 1)])


    def permutate(self, permutation: Permutation) -> "BinaryVector":
        permutated = [0 for _ in range(len(self))]
        for i in range(len(self)):
            permutated[permutation[i]] = self.values[i]

        return BinaryVector(permutated)


    @classmethod
    def _random_vector(cls, d: int, index: int | None = None) -> "BinaryVector":
        vals = []
        for i in range(d):
            vals.append(randint(0, 1))
        assert len(vals) == d
        return BinaryVector(vals, index)

    @classmethod
    def random_vector(cls, d: int, index: int | None = None) -> "BinaryVector":
        vals = []
        size = 128
        for block_i in range(d // size):
            rand_block = getrandbits(size)
            for _ in range(size):
                vals.append(rand_block % 2)
                rand_block >>= 1
        rand_block = getrandbits(size)
        for _ in range(d % size):
            vals.append(rand_block % 2)
            rand_block >>= 1
        assert len(vals) == d
        return BinaryVector(vals, index)



    def flip_bit(self, i: int) -> None:
        self.values[i] = (self.values[i] + 1) % 2

    @classmethod
    def from_str(cls, string: str, index: int | None = None) -> "BinaryVector":
        return BinaryVector([int(coord) for coord in string[1:-1].split(",")], index)  # 1:-1 because of parentheses


    def store_str(self) -> str:
        return "".join(map(str, self.values))

    @classmethod
    def from_store_str(cls, string: str, index: int | None = None) -> "BinaryVector":
        vals = []
        for bit in string:
            if bit == "1":
                vals.append(1)
            else:
                vals.append(0)
        return BinaryVector(vals, index)

    ###############################
    # special methods
    ###############################
    def __len__(self) -> int:
        return len(self.values)

    def __getitem__(self, index: int) -> int:
        return self.values[index]

    def __setitem__(self, index: int, value: int) -> None:
        self.values[index] = value

    def __add__(self, other: "BinaryVector") -> "BinaryVector":
        assert len(self) == len(other)
        return BinaryVector([(self[i] + other[i]) % 2 for i in range(len(self))])

    def __sub__(self, other: "BinaryVector") -> "BinaryVector":
        return BinaryVector([(self[i] - other[i]) % 2 for i in range(len(self))])

    def __str__(self) -> str:
        return "(" + ", ".join(map(str, self.values)) + ")"

    def __eq__(self, other):
        assert len(self) == len(other)
        return self.values == other.values


