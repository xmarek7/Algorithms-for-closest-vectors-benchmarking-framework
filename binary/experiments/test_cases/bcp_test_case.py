import os

from binary.experiments.test_runs.test_setup import BCPTestSetup
from common.vectors.binary_vector import BinaryVector


class BCPTestCase:
    PATH_PREFIX = "binary/test_files/generated_tc"
    def __init__(self, L: list[BinaryVector], R: list[BinaryVector], dist: int, a: BinaryVector, b: BinaryVector, index: int) -> None:
        """
        :param L: first searched set
        :param R: second searched set
        :param dist: distance between the implanted pair
        :param a: first vector from the implanted pair (is in L)
        :param b: second vector from the implanted pair (is in R)
        :param index: the index of the test case (i.e. identifier)
        """
        assert len(L) == len(R)
        self.L = L
        self.R = R
        self.a = a
        self.b = b

        self.dim = len(L[0])
        self.size = len(R)
        self.dist = dist
        self.index = index

    def __str__(self) -> str:
        return f"dim: {self.dim}, size: {self.size}, dist: {self.dist}, index: {self.index}"


    def store(self) -> None:
        dirpath = f"{self.PATH_PREFIX}/dim_{self.dim}/size_{self.size}/dist_{self.dist}"
        os.makedirs(dirpath, exist_ok=True)
        self._store_to_file(dirpath + f"/{self.index}.bcptc")



    def _store_to_file(self, filepath: str) -> None:
        with open(filepath, "w") as f:
            print(str(self.dim), file=f)
            print(str(self.size), file=f)
            print(str(self.dist), file=f)
            print(str(self.index), file=f)

            print("[", file=f)
            for v in self.L:
                print(v.store_str(), file=f)
            print("]", file=f)
            print("[", file=f)
            for v in self.R:
                print(v.store_str(), file=f)
            print("]", file=f)

            assert self.a.id is not None
            assert self.b.id is not None
            print(str(self.a.id), file=f)
            print(str(self.b.id), file=f)


    @classmethod
    def load(cls, setup: BCPTestSetup, index: int) -> "BCPTestCase":
        filepath = f"{cls.PATH_PREFIX}/{setup.path()}/{index}.bcptc"
        return cls._load_file(filepath)

    @classmethod
    def _load_file(cls, filepath: str) -> "BCPTestCase":
        L = []
        R = []
        l_i = 0
        r_i = 0
        with open(filepath, "r") as file:
            dim = int(file.readline().strip())
            size = int(file.readline().strip())
            dist = int(file.readline().strip())
            index = int(file.readline().strip())

            assert file.readline().strip() == "[" # opening parentheses for L
            line = file.readline().strip()
            while line != "]":
                L.append(BinaryVector.from_store_str(line, l_i))
                line = file.readline().strip()
                l_i += 1
            assert file.readline().strip() == "[" # opening parentheses for R
            line = file.readline().strip()
            while line != "]":
                R.append(BinaryVector.from_store_str(line, r_i))
                line = file.readline().strip()
                r_i += 1
            a_id = int(file.readline().strip())
            b_id = int(file.readline().strip())
        a = L[a_id]
        b = R[b_id]
        assert len(L) == len(R) and len(L) == size
        assert a.hamming_distance(b) == dist
        return BCPTestCase(L, R, dist, a, b, index)


