import os

from real.experiments.test_runs.test_setup import NNTestSetup
from common.vectors.float_vector import FloatVector


class NNTestCase:
    PATH_PREFIX = "real/test_files/generated_tc"
    def __init__(self, P: list[FloatVector], answer: FloatVector, query: FloatVector, queries: list[FloatVector],
                 test_dist: float, index: int, actual_dist: float) -> None:
        """
        Unified test case for the nearest neighbor algorithms
        (a, q) together form the implanted pair
        :param P: the searched set, contains a
        :param answer: first element of the implanted pair, is in P, aka the expected answer to NN query
        :param query: the query to test, second element of the implanted pair
        :param queries: the list of queries used for time testing
        :param test_dist: the distance between the q and a (aka the distance of the implanted pair)
        :param index: the index of the test case (i.e. identifier)
        """
        self.dim = len(P[0])
        self.size = len(P)
        self.test_dist = test_dist
        self.index = index
        self.actual_dist = actual_dist  # actual distance of the implanted pair

        self.P = P
        self.answer = answer # the actual implanted pair
        self.query = query

        self.queries = queries


    def __str__(self) -> str:
        return f"dim: {self.dim}, size: {self.size}, dist: {self.test_dist}, index: {self.index}, actual_dist: {self.actual_dist}"

    def store(self) -> None:
        dirpath = f"{self.PATH_PREFIX}/dim_{self.dim}/size_{self.size}/dist_{self.test_dist}"
        os.makedirs(dirpath, exist_ok=True)
        self._store_to_file(dirpath + f"/{self.index}.nntc")

    def _store_to_file(self, filepath: str):
        with open(filepath, "w") as f:
            print(str(self.dim), file=f)
            print(str(self.size), file=f)
            print(str(self.test_dist), file=f)
            print(str(self.index), file=f)
            print(str(self.actual_dist), file=f)
            print("[", file=f)
            for v in self.P:
                print(str(v), file=f)
            print("]", file=f)
            assert self.answer.id is not None
            print(str(self.answer.id), file=f)
            print(str(self.query), file=f)
            print("[", file=f)
            for q in self.queries:
                print(str(q), file=f)
            print("]", file=f)

    @classmethod
    def load(cls, setup: NNTestSetup, index: int) -> "NNTestCase":
        filepath = f"{cls.PATH_PREFIX}/{setup.path()}/{index}.nntc"
        return cls._load_file(filepath)

    @classmethod
    def _load_file(cls, filepath: str) -> NNTestCase:
        P = []
        p_i = 0
        queries = []
        with open(filepath, "r") as file:
            dim = int(file.readline().strip())
            size = int(file.readline().strip())
            test_dist = int(file.readline().strip())
            index = int(file.readline().strip())
            actual_dist = float(file.readline().strip())
            assert file.readline().strip() == "[" # opening parentheses for L
            line = file.readline().strip()
            while line != "]":
                P.append(FloatVector.from_str(line, p_i))
                line = file.readline().strip()
                p_i += 1
            assert len(P) == size
            answer_id = int(file.readline().strip())
            assert answer_id < size
            answer = P[answer_id]
            query = FloatVector.from_str(file.readline().strip())

            assert file.readline().strip() == "["  # opening parentheses for queries
            line = file.readline().strip()
            while line != "]":
                queries.append(FloatVector.from_str(line))
                line = file.readline().strip()
        return NNTestCase(
            P=P,
            answer=answer,
            query=query,
            queries=queries,
            test_dist=test_dist,
            index=index,
            actual_dist=actual_dist,
        )









