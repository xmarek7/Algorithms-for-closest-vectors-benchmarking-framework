from real.experiments.test_cases.integer_tc_generator import NNIntegerTestCaseGenerator
from real.experiments.test_runs.test_setup import NNTestSetup


def generate(setup: NNTestSetup):
    print("\nGENERATION STARTED\n")
    tcg = NNIntegerTestCaseGenerator(
        dim=setup.dim,
        size=setup.size,
        dist=setup.dist,
        dist_margin=setup.dist_margin,
        min_val=setup.min_val,
        max_val=setup.max_val,
        n_queries=setup.n_queries,
    )
    tcg.generate_and_store_series(setup.count_tc)
    print("\nGENERATION FINISHED\n")
