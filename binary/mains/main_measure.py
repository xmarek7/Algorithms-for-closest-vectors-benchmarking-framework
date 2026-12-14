
from binary.experiments.test_runs.test_setup import BCPTestSetup
from common.results_handler import ResultsHandler, SERIES
from binary.experiments.test_runs.test_runner import BCPTestRunner

RUNTIME = "runtime"
COMPARES = "compares"

def measure(setup: BCPTestSetup, times: bool, memory: bool):
    res_handler = ResultsHandler(setup, "binary")
    runner = BCPTestRunner(setup)

    if times:
        print("\nMEASURING RUNTIMES\n")
        runner.measure_time_all()

        res_handler.expect_types([("runtime", SERIES), ("compares", SERIES)])
        for builder in setup.builders:
            res_handler.store_series(builder.name, builder.params(), runner.get_runtimes(builder), RUNTIME)
            res_handler.store_series(builder.name, builder.params(), runner.get_compares(builder), COMPARES)

        print("\nFINISHED MEASURING RUNTIMES\n")

    if memory:
        print("\nMEASURING MEMORY USAGE\n")
        runner.measure_memory_all()

        mem_str = "memory" if setup.mem_unit_str == "" else f"memory_{setup.mem_unit_str}"
        res_handler.expect_types([(mem_str, SERIES)])
        for builder in setup.builders:
            res_handler.store_series(builder.name, builder.params(), runner.get_memory(builder), mem_str)

        print("\nFINISHED MEASURING MEMORY USAGE\n")

