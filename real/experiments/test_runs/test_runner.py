from _tracemalloc import start, reset_peak, get_traced_memory, stop
from time import time

from common.seed_setter import set_seed, VectorType
from real.experiments.builders.nn_builder import NNBuilder, Key
from real.experiments.test_cases.nn_test_case import NNTestCase
from real.experiments.test_runs.test_setup import NNTestSetup

BuildTime = float
AnswerQueryTime = float
AvgQueryTime = float
Compares = int
AvgCompares = int
BuildMemoryUsage = float
AvgQueryMemoryUsage = float

class NNTestRunner:
    def __init__(self, setup: NNTestSetup):
        self.setup = setup

        self.build_times: dict[Key, list[BuildTime]] = {}
        self.answer_query_times: dict[Key, list[AnswerQueryTime]] = {}
        self.avg_random_query_times: dict[Key, list[AvgQueryTime]] = {}
        self.answer_query_compares: dict[Key, list[Compares]] = {}
        self.avg_random_query_compares: dict[Key, list[AvgCompares]] = {}
        self.success: dict[Key, int] = {}

        self.build_memory: dict[Key, list[BuildMemoryUsage]] = {}
        self.avg_query_memory: dict[Key, list[AvgQueryMemoryUsage]] = {}

        for builder in self.setup.builders:
            self.build_times[builder.key()] = []
            self.answer_query_times[builder.key()] = []
            self.avg_random_query_times[builder.key()] = []
            self.answer_query_compares[builder.key()] = []
            self.avg_random_query_compares[builder.key()] = []
            self.success[builder.key()] = 0

            self.build_memory[builder.key()] = []
            self.avg_query_memory[builder.key()] = []

    ##################
    # run methods
    ##################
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


    def measure_time_one_tc(self, index: int) -> None:
        assert index < self.setup.count_tc
        tc, load_t = self._load_tc(index)
        print(f"\nMEASURING BUILDTIME AND QUERY TIME FOR TEST CASE {index} (loaded in {load_t})")
        for builder in self.setup.builders:
            print(f"\n  Testing algo {builder.name}:{builder.params()}: {index}")
            self._seed(index)

            start_t = time()
            nn = builder.build(tc.P)
            end_t = time()
            build_time = end_t - start_t
            self.build_times[builder.key()].append(build_time)
            print(f"    Build finished in {build_time}")
            nn.get_compares_and_reset()

            start_t = time()
            ans = nn.query(tc.query)
            end_t = time()
            query_time = end_t - start_t
            self.answer_query_times[builder.key()].append(query_time)
            self.answer_query_compares[builder.key()].append(nn.get_compares_and_reset())
            hit = ans is not None and (ans.id == tc.answer.id or ans.euclidean_distance(tc.query) <= tc.answer.euclidean_distance(tc.query))
            self.success[builder.key()] += 1 if hit else 0
            print(f"    Implanted pair query finished in {query_time} with {"SUCCESS" if hit else "FAILURE"}")

            start_t = time()
            for query in tc.queries:
                ans = nn.query(query)
            end_t = time()
            avg_query_time = (end_t - start_t) / self.setup.n_queries
            self.avg_random_query_times[builder.key()].append(avg_query_time)
            self.avg_random_query_compares[builder.key()].append(int(nn.get_compares_and_reset() / self.setup.n_queries))
            print(f"    {self.setup.n_queries} random queries finished with avg time {avg_query_time}")

    def measure_memory_one_tc(self, index: int) -> None:
        assert index < self.setup.memory_tc
        tc, load_t = self._load_tc(index)
        print(f"\nMeasuring memory for test case {index} (loaded in {load_t})\n")
        for builder in self.setup.builders:
            print(f"  Testing algo {builder.name}:{builder.params()}: {index}")
            self._seed(index)

            start()
            reset_peak()
            start_t = time()
            base, _ = get_traced_memory()
            nn = builder.build(tc.P)
            _, peak = get_traced_memory()
            end_t = time()
            stop()

            build_mem = (peak - base) // self.setup.memory_unit
            self.build_memory[builder.key()].append(build_mem)
            print(f"    Build finished in {end_t - start_t} with mem usage {build_mem} {self.setup.mem_unit_str}")

            total_mem = 0
            start_t = time()
            start()
            reset_peak()
            for query in tc.queries:
                base, _ = get_traced_memory()
                ans = nn.query(query)
                _, peak = get_traced_memory()
                reset_peak()
                total_mem += peak - base
            stop()
            end_t = time()
            avg_query_mem = (total_mem / self.setup.n_queries) // self.setup.memory_unit

            self.avg_query_memory[builder.key()].append(avg_query_mem)
            print(f"    {self.setup.n_queries} random queries finished with avg time "
                  f"{(end_t - start_t) / self.setup.n_queries} and mem {avg_query_mem} {self.setup.mem_unit_str}\n")

    #################
    # helpers
    ###############
    def _seed(self, index: int) -> None:
        set_seed(VectorType.INTEGER, self.setup.dim, self.setup.size, self.setup.dist, index)

    def _load_tc(self, index: int) -> tuple[NNTestCase, float]:
        start_t = time()
        tc = NNTestCase.load(self.setup, index)
        end_t = time()
        return tc, end_t - start_t
    ##################################
    # measurements extractions methods
    ##################################
    def get_build_times(self, builder: NNBuilder) -> list[BuildTime]:
        return self.build_times[builder.key()]

    def get_answer_query_times(self, builder: NNBuilder) -> list[AnswerQueryTime]:
        return self.answer_query_times[builder.key()]

    def get_avg_random_query_time(self, builder: NNBuilder) -> list[AvgQueryTime]:
        return self.avg_random_query_times[builder.key()]

    def get_answer_query_compares(self, builder: NNBuilder) -> list[Compares]:
        return self.answer_query_compares[builder.key()]

    def get_avg_random_query_compares(self, builder: NNBuilder) -> list[AvgCompares]:
        return self.avg_random_query_compares[builder.key()]

    def get_success_rate(self, builder: NNBuilder) -> float:
        return self.success[builder.key()] / self.setup.count_tc

    def get_build_memory(self, builder: NNBuilder) -> list[BuildMemoryUsage]:
        return self.build_memory[builder.key()]

    def get_avg_query_memory(self, builder: NNBuilder) -> list[AvgQueryMemoryUsage]:
        return self.avg_query_memory[builder.key()]


