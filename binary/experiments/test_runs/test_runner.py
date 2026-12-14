from time import time
from tracemalloc import reset_peak, get_traced_memory, start, stop

from binary.experiments.builders.bcp_builder import Key, BCPBuilder
from binary.experiments.test_cases.bcp_test_case import BCPTestCase
from binary.experiments.test_runs.test_setup import BCPTestSetup
from common.seed_setter import set_seed, VectorType



Runtime = float
Compares = int
MemoryUsage = float

class BCPTestRunner:
    def __init__(self, setup: BCPTestSetup) -> None:
        self.setup = setup
        self.runtimes: dict[Key, list[Runtime]] = {}
        self.compares: dict[Key, list[Compares]] = {}
        self.memory: dict[Key, list[Compares]] = {}
        for builder in self.setup.builders:
            self.runtimes[builder.key()] = []
            self.compares[builder.key()] = []
            self.memory[builder.key()] = []

    def measure_time_all(self) -> None:
        self.measure_time_first(self.setup.count_tc)

    def measure_memory_all(self) -> None:
        self.measure_memory_first(self.setup.memory_tc)

    def measure_time_first(self, count: int) -> None:
        assert count <= self.setup.count_tc
        for i in range(count):
            self.measure_time_one_tc(i)

    def measure_memory_first(self, count: int) -> None:
        assert count <= self.setup.memory_tc
        for i in range(count):
            self.measure_memory_one_tc(i)

    def measure_time_one_tc(self, i: int) -> None:
        assert i < self.setup.count_tc
        tc, load_t = self._load_tc(i)
        print(f"\nMeasuring time for test case {i} (loaded in {load_t})\n")
        for builder in self.setup.builders:
            self._seed(i)
            bcp = builder.build(tc.L, tc.R)

            start_t = time()
            a, b = bcp.run()
            end = time()
            runtime = end - start_t
            assert a.hamming_distance(b) <= tc.dist  # no good pair was found
            if tc.a.id != a.id or tc.b.id != b.id:
                print("    Some other closest pair found")
            print(f"  Time measure of {builder.name}:{builder.params()}: {i} finished in {runtime}")
            self.runtimes[builder.key()].append(runtime)
            self.compares[builder.key()].append(bcp.compares)

    def measure_memory_one_tc(self, i: int) -> None:
        assert i < self.setup.count_tc
        tc, load_t = self._load_tc(i)
        print(f"\nMeasuring memory usage for test case {i} (loaded in {load_t})\n")
        for builder in self.setup.builders:
            self._seed(i)
            bcp = builder.build(tc.L, tc.R)

            start()
            reset_peak()

            start_t = time()
            base, _ = get_traced_memory()
            a, b = bcp.run()
            _, peak = get_traced_memory()
            end_t = time()

            stop()
            assert a.hamming_distance(b) <= tc.dist # no good pair was found
            if tc.a.id !=  a.id or tc.b.id != b.id:
                print("    Some other closest pair found")
            used_mem = (peak - base) // self.setup.memory_unit

            print(f"  Memory measure of {builder.name}:{builder.params()}: {i} finished in {end_t - start_t} with memory {used_mem} {self.setup.mem_unit_str}")
            self.memory[builder.key()].append(used_mem)

    def get_runtimes(self, builder: BCPBuilder) -> list[Runtime]:
        return self.runtimes[builder.key()]

    def get_compares(self, builder: BCPBuilder) -> list[Compares]:
        return self.compares[builder.key()]

    def get_memory(self, builder: BCPBuilder) -> list[MemoryUsage]:
        return self.memory[builder.key()]




    def _seed(self, index: int) -> None:
        set_seed(VectorType.BINARY, self.setup.dim, self.setup.size, self.setup.dist, index)

    def _load_tc(self, index: int) -> tuple[BCPTestCase, float]:
        start_t = time()
        tc = BCPTestCase.load(self.setup, index)
        end_t = time()
        return tc, end_t - start_t