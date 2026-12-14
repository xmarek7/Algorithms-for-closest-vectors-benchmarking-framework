from common.results_handler import ResultsHandler, SERIES, SINGLE_VAL
from real.experiments.test_runs.test_runner import NNTestRunner
from real.experiments.test_runs.test_setup import NNTestSetup

BUILD_TIME = "build_time"
AVG_QUERY_TIME = "avg_query_time"
AVG_QUERY_COMPARES = "avg_query_compares"
SUCCESS_RATE = "success_rate"
EST_BCP_TIME = "est_bcp_time"

def measure(setup: NNTestSetup, times: bool, memory: bool):
    res_handler = ResultsHandler(setup, "real")
    runner = NNTestRunner(setup)

    if times:
        print("\nMEASURING RUNTIMES\n")
        runner.measure_time_all()
        res_handler.expect_types([
            (BUILD_TIME, SERIES),
            (AVG_QUERY_TIME, SERIES),
            (AVG_QUERY_COMPARES, SERIES),
            (SUCCESS_RATE, SINGLE_VAL),
            (EST_BCP_TIME, SINGLE_VAL),
        ])
        for builder in setup.builders:
            build_times = runner.get_build_times(builder)
            avg_query_times = runner.get_avg_random_query_time(builder)
            est_bcp_time = estimate_bcp_time(setup, build_times, avg_query_times)
            success_rate = runner.get_success_rate(builder)
            res_handler.store_series(builder.name, builder.params(), build_times , BUILD_TIME)
            res_handler.store_series(builder.name, builder.params(), avg_query_times, AVG_QUERY_TIME)
            res_handler.store_series(builder.name, builder.params(), runner.get_avg_random_query_compares(builder), AVG_QUERY_COMPARES)
            res_handler.store_value(builder.name, builder.params(), success_rate, SUCCESS_RATE)
            res_handler.store_value(builder.name, builder.params(), est_bcp_time, EST_BCP_TIME)

        print("\nFINISHED MEASURING RUNTIMES\n")


    if memory:
        print("\nMEASURING MEMORY USAGE\n")
        runner.measure_memory_all()

        build_mem_str = "build_memory" if setup.mem_unit_str == "" else f"build_memory_{setup.mem_unit_str}"
        avg_query_mem_str = "avg_query_memory" if setup.mem_unit_str == "" else f"avg_query_memory_{setup.mem_unit_str}"
        res_handler.expect_types([
            (build_mem_str, SERIES),
            (avg_query_mem_str, SERIES),
        ])
        for builder in setup.builders:
            res_handler.store_series(builder.name, builder.params(), runner.get_build_memory(builder), build_mem_str)
            res_handler.store_series(builder.name, builder.params(), runner.get_avg_query_memory(builder), avg_query_mem_str)

        print("\nFINISHED MEASURING MEMORY USAGE\n")


def estimate_bcp_time(setup: NNTestSetup, build_times: list[float], avg_query_times: list[float]) -> float:
    avg_build_time = sum(build_times) / len(build_times)
    expected_query_time = sum(avg_query_times) / len(avg_query_times)
    return avg_build_time + expected_query_time * setup.size