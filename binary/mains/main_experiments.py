from binary.experiments.test_runs.test_runner import BCPTestRunner
from binary.experiments.test_runs.test_setup import BCPTestSetup


def experiment(setup: BCPTestSetup, experiment_count: int):
    if experiment_count > setup.count_tc:
        raise ValueError("Too many experiments selected for experiments")
    if len(setup.builders) == 0:
        raise ValueError("No algorithms selected to run")
    print(f"\nEXPERIMENTING WITH RUNTIMES AND PARAMS USING FIRST {experiment_count} TEST CASES\n")

    runner = BCPTestRunner(setup)
    runner.measure_time_first(experiment_count)
    print("\nEXPERIMENTING FINISHED\n")
    print("\nRESULTS\n")
    for builder in setup.builders:
        runtimes = runner.get_runtimes(builder)
        print(f" {builder.name}:{builder.params()}: avg runtime {sum(runtimes)/len(runtimes):}\n")





