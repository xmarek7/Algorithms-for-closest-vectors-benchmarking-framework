from time import time

from binary.experiments.test_cases.bcp_test_case import BCPTestCase


class BCPTestCaseGenerator:
    def generate(self, i: int) -> BCPTestCase:
        raise NotImplementedError("abstract class")

    def gen_and_store(self, index: int) -> None:
        self.generate(index).store()

    def generate_and_store_series(self, count_tc: int) -> None:
        for i in range(count_tc):
            start = time()
            self.gen_and_store(i)
            print(f"{i} generated and stored in {time() - start} seconds")

    def generate_series(self, count_tc: int) -> list[BCPTestCase]:
        return [self.generate(i) for i in range(count_tc)]