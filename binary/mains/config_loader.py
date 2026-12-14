from json import load

from binary.experiments.builders.exhaustive_builder import ExhaustiveBuilder
from binary.experiments.builders.multi_index_builder import MultiIndexHashingBuilder
from binary.experiments.builders.rcp_lsh_builder import RCP_LSHBuilder
from binary.algorithms.windowed.windowed import DEVIATION, AT_MOST, EXACT, WeightCriteria
from binary.experiments.builders.windowed_builder import WindowedBuilder
from binary.experiments.test_runs.test_setup import BCPTestSetup
from common.utils import bool_raw


def load_config_json(path: str) -> BCPTestSetup:
    with open(path, "r") as json_f:
        raw = load(json_f)

    setup = raw["BCP_SETUP"]
    dim = int(setup["dim"])
    size = int(setup["size"])
    dist = int(setup["dist"])
    count_tc = int(setup["count_tc"])
    memory_tc = int(setup["memory_tc"])
    memory_unit = setup["memory_unit"]

    to_run = raw["TO_RUN"]
    run_rcp = bool_raw(to_run["RUN_RCP_LSH"])
    run_windowed = bool_raw(to_run["RUN_WINDOWED"])
    run_multiindex = bool_raw(to_run["RUN_MIH"])
    run_exhaustive = bool_raw(to_run["RUN_EXHAUSTIVE"])

    win_builders = windowed_builders(raw["WINDOWED_ARGS"], dist, run_windowed)
    rcp_builders = rcp_lsh_builders(raw["RCP_LSH_ARGS"], dist, run_rcp)
    multiindex_builders = multiindex_hashing_builders(raw["MIH_ARGS"], dist, run_multiindex)

    all_builders = rcp_builders + win_builders + multiindex_builders + exhaustive_search_builder(dist, run_exhaustive)

    return BCPTestSetup(dim=dim, size=size, dist=dist, count_tc=count_tc, memory_unit=memory_unit, memory_tc=memory_tc,
                        builders=all_builders)


def windowed_builders(raw, dist: int, run: bool) -> list[WindowedBuilder]:
     builders = []
     if not run or len(raw) == 0:
         print("Windowed skipped")
         return builders
     print("Running Windowed")
     for entry in raw:
         size_thresh = int(entry["size"])
         branch_factor = int(entry["branches"])
         criteria = criteria_raw(entry["weight_criteria"])
         epsilon = epsilon_raw(entry["epsilon"])
         builders.append(
             WindowedBuilder(radius=dist,
                             size_threshold=size_thresh,
                             branch_factor=branch_factor,
                             criteria=criteria,
                             epsilon=epsilon
                             )
         )
     return builders


def rcp_lsh_builders(raw, dist: int, run: bool) -> list[RCP_LSHBuilder]:
    builders = []
    if not run or len(raw) == 0:
        print("RCP LSH skipped")
        return builders
    print("Running RCP LSH")
    for entry in raw:
        k = int(entry["k"])
        builders.append(
            RCP_LSHBuilder(radius=dist,
                           k=k
            )
        )
    return builders

def multiindex_hashing_builders(raw, dist: int, run: bool) -> list[MultiIndexHashingBuilder]:
    builders = []
    if not run or len(raw) == 0:
        print("MIH skipped")
        return builders
    print("Running MIH")
    for entry in raw:
        substr_len = int(entry["z"])
        builders.append(
            MultiIndexHashingBuilder(
                radius=dist,
                substr_len=substr_len
            )
        )
    return builders


def exhaustive_search_builder(dist : int, run: bool) -> list[ExhaustiveBuilder]:
    if not run:
        print("Exhaustive search skipped")
        return  []
    print("Running Exhaustive search")
    return [ExhaustiveBuilder(radius=dist)]

###########################
# json -> python translators
###########################



def criteria_raw(string: str) -> WeightCriteria:
    if string.lower() == "exact":
        return EXACT
    elif string.lower() == "at_most":
        return AT_MOST
    elif string.lower() == "deviation":
        return DEVIATION
    else:
        raise ValueError("Invalid weight criteria for windowed")

def epsilon_raw(epsilon: int | str) -> None | int:
    if isinstance(epsilon, int):
        return epsilon
    elif epsilon.lower() == "none":
        return None
    raise ValueError("Invalid epsilon value")
