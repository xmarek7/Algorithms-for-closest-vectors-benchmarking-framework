import argparse

from real.mains.main_experiments import experiment
from real.mains.main_generate import generate
from real.mains.main_measure import measure
from real.mains.config_loader import load_config_json


def main() -> None:
    print("TESTING FRAMEWORK FOR NEAREST NEIGHBOR ALGORITHMS SOLVING THE BICHROMATIC CLOSEST PAIR OVER REAL VECTORS\n")

    parser = argparse.ArgumentParser(description="Handle generate, measure, and experiments switches.")
    parser.add_argument("-g", "--generate", action="store_true", help="run test case generation")
    parser.add_argument("-t", "--time", action="store_true", help="measure runtimes and recall, and store it")
    parser.add_argument("-m", "--memory", action="store_true",
                        help="measure and store memory usage for a subset of test cases")
    parser.add_argument("-e", "--experiments", type=int, default=None,
                        metavar="count_cases",
                        help="runs counts_cases first test cases, measuring their runtime and recall, only prints the results")
    parser.add_argument("-c", "--config", type=str, default=None,
                        metavar="PATH", help="path to the config file")
    args = parser.parse_args()

    if args.config is None:
        parser.error("Path to config file must be specified")
    if not any([args.generate, args.time, args.memory, args.experiments]):
        parser.error("at least one of -g, -t, -m, -e is required")
    if args.experiments is not None and (args.time or args.memory):
        parser.error("at most one of -e or (-t, -m) is allowed")
    if args.experiments is not None and args.experiments <= 0:
        parser.error("count cases must be positive")

    setup = load_config_json(args.config)
    print("")
    setup.print_summary()

    if args.generate:
        generate(setup)
    if args.time or args.memory:
        measure(setup, args.time, args.memory)
    elif args.experiments:
        experiment(setup, args.experiments)




################
# MAIN funct
############
if __name__ == "__main__":
    main()


