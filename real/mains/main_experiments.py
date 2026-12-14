from real.experiments.test_runs.test_runner import NNTestRunner
from real.experiments.test_runs.test_setup import NNTestSetup


def experiment(setup: NNTestSetup, experiment_count: int):
    if experiment_count > setup.count_tc:
        raise ValueError("Too many experiments selected for experiments")
    print(f"\nEXPERIMENTING WITH RUNTIMES AND PARAMS USING FIRST {experiment_count} TEST CASES\n")

    runner = NNTestRunner(setup)
    runner.measure_time_first(experiment_count)
    print("\nRESULTS\n")
    for builder in setup.builders:
        build_times = runner.get_build_times(builder)
        query_times = runner.get_avg_random_query_time(builder)
        print(f"{builder.name}:{builder.params()}")
        avg_build_time = sum(build_times)/len(build_times)
        avg_query_time = sum(query_times) / len(query_times)
        print(f"  avg build time {avg_build_time}")
        print(f"  avg query time {avg_query_time}")
        print(f"  success rate   {runner.success[builder.key()] / experiment_count}")
        print(f"  est bcp time   {avg_query_time * setup.size + avg_build_time }")
        print("\n")

    print("\nEXPERIMENTING FINISHED\n")