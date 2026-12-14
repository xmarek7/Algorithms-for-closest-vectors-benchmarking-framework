# Algorithms for closest vectors - Benchmarking framework
#### Author: Tomáš Marek
Developed as a part of the thesis Algorithms for closest vectors. A Python testing framework for comparing algorithms that solve the **bichromatic closest pair (BCP)** problem: given two sets of vectors `L` and `R`, find a pair `(l, r)` with the smallest distance. The project has two parts:

- **`binary/`**: $r$-BCP over binary vectors, using Hamming distance
- **`real/`**: BCP over real vectors, using Euclidean distance, through reduction to Nearest Neighbor algorithms

For each setup, the framework generates test cases, runs the selected algorithms with selected parameters, and records runtimes, comparisons (actual distance computations), success rate and memory usage.

## Algorithms

| Part | Algorithms |
|------|------------|
| `binary` | RCP-LSH (Random Coordinate Projection), Windowed, MIH (Multi-Index Hashing), Exhaustive search |
| `real` | Annoy, Hierarchical $k$-means tree, HNSWG, IVFFlat, LCCS-LSH, LSL-LSH (inspired from LSB-Forest), Multi-Probe LSH, Linear scan |

## Requirements

Python 3.14 or higher. There are no third-party dependencies.

## Usage

Run from the project root, the binary and real part have separate entry points

```
python main_binary.py -c <config.json> [-g] [-t] [-m] [-e N]
python main_real.py   -c <config.json> [-g] [-t] [-m] [-e N]
```

| Flag | Action |
|------|--------|
| `-c PATH` | Config file (required) |
| `-g` | Generate test cases |
| `-t` | Measure runtimes (and recall for real) and store the results |
| `-m` | Measure memory usage on a subset of test cases and store the results |
| `-e N` | Quick experiments on the first `N` test cases; prints results only (cannot be combined with `-t`/`-m`) |

Example:

```
python main_binary.py -c binary/config_template.json -g -t
python main_real.py -c real/configs/dim_30/size_1_000/dist_16/config.json -e 5
```

## Configuration

Configs are JSON files. Start from `binary/config_template.json` or `real/config_template.json`. A config has these sections:

- **Setup** (`BCP_SETUP` / `NN_SETUP`): dimension, set size, search distance, number of test cases, and the number of test cases and unit used for memory measurement.
- **`TO_RUN`**: which algorithms to run.
- **`*_ARGS`**: a list of parameter sets per algorithm. Each entry is run as a separate configuration. An empty list skips the algorithm.

Ready-made configs for the real-vector experiments (as used in the thesis) are in `real/configs/dim_*/size_*/dist_*/`.

## Layout

```
main_binary.py, main_real.py   entry points
binary/ , real/
  algorithms/                  algorithm implementations
  experiments/                 algorithm instance builders, test case generators, test runners
  mains/                       entry points for test case generation, config loading, and measurements
  test_files/                  generated test cases and stored results
common/                        shared utilities
```

Results are stored as CSV under `<binary|real>/test_files/results/`, with a summary file per measured value (min, max, median, average) and the raw series per algorithm and parameter set. Generated test cases are git-ignored.

## Adding new algorithms 
**Binary vectors**
  1. Create class inheriting from `binary/algorithms/bcp.py`, that implements the algorithm
  2. Create class inheriting from `binary/experiments/builder/bcp_builder.py`, that applies selected algorithm parameters to test cases
  3. Extend the `binary/mains/config_loader.py` class to load parameters for the new algorithm (and include them in the config)
  
**Real vectors**
  1. Create class inheriting from `real/algorithms/nearest_neighbor.py`, that implements the algorithm
  2. Create class inheriting from `real/experiments/builders/nn_builder.py`, that applies selected algorithm parameters to test cases
  3. Extend the `real/mains/config_loader.py` class to load parameters for the new algorithm (and include them in the config)
  
## Adding new vectors distributions
Note that the framework does NOT support handling several test case generators at once, only one can be used at the same time

**Binary vectors**
  1. Create class inheriting from `binary/experiments/test_cases/test_case_generator.py`, that generates vectors with required distribution
  2. Connect the new class in `binary/mains/main_generate.py`
  3. Change the `binary/mains/config_loader.py` as required by the new generator, along the config files

**Real vectors**
  1. Create class inheriting from `real/experiments/test_cases/nn_test_case_generator.py`, that generates vectors with required distribution
  2. Connect the new class in `real/mains/main_generate.py`
  3. Change the `real/mains/config_loader.py` as required by the new generator, along the config files

## License

This project is released under the [MIT License](LICENSE).