from time import time

from real.experiments.test_cases.nn_test_case import NNTestCase


class NNTestCaseGenerator:
    def generate(self, index: int) -> NNTestCase:
        raise NotImplementedError("abstract class")

    def generate_and_store(self, index: int) -> None:
        self.generate(index).store()

    def generate_series(self, count_tc: int) -> list[NNTestCase]:
        return [self.generate(i) for i in range(count_tc)]

    def generate_and_store_series(self, count_tc: int) -> None:
        for i in range(count_tc):
            start = time()
            self.generate_and_store(i)
            print(f"{i} generated and stored in {time() - start} seconds")