from binary.experiments.test_cases.uniform_tc_generator import UniformTestCaseGenerator
from binary.experiments.test_runs.test_setup import BCPTestSetup


def generate(setup: BCPTestSetup):
    print("\nGENERATION STARTED\n")
    tcg = UniformTestCaseGenerator(setup.dim, setup.size, setup.dist)
    tcg.generate_and_store_series(setup.count_tc)
    print("\nGENERATION FINISHED\n")

