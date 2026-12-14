from json import load

from common.utils import bool_raw
from real.experiments.builders.annoy_builder import AnnoyBuilder
from real.experiments.builders.hk_means_tree_builder import HKMeansTreeBuilder
from real.experiments.builders.hnswg_builder import HNSWGBuilder
from real.experiments.builders.ivfflat_builder import IVFFlatBuilder
from real.experiments.builders.lccs_lsh_builder import LCCS_LSHBuilder
from real.experiments.builders.linear_scan_builder import LinearScanBuilder
from real.experiments.builders.ls_list_builder import LSListBuilder
from real.experiments.builders.multiprobe_builder import MultiProbeBuilder
from real.experiments.test_runs.test_setup import NNTestSetup


def load_config_json(path: str) -> NNTestSetup:
    with open(path, "r") as json_f:
        raw = load(json_f)

    setup = raw["NN_SETUP"]
    dim = setup["dim"]
    min_val = setup["min_val"]
    max_val = setup["max_val"]
    size = setup["size"]
    dist = setup["dist"]
    dist_margin = setup["dist_margin"]
    n_queries = setup["n_queries"]
    count_tc = setup["count_tc"]
    memory_tc = setup["memory_tc"]
    memory_unit = setup["memory_unit"]

    to_run = raw["TO_RUN"]
    run_annoy = bool_raw(to_run["ANNOY"])
    run_hk_means_tree = bool_raw(to_run["HKM_TREE"])
    run_hnswg = bool_raw(to_run["HNSWG"])
    run_ivfflat = bool_raw(to_run["IVFFLAT"])
    run_lccs_lsh = bool_raw(to_run["LCCS_LSH"])
    run_ls_list = bool_raw(to_run["LSL_LSH"])
    run_multiprobe = bool_raw(to_run["MP_LSH"])
    run_linear_scan = bool_raw(to_run["LINEAR_SCAN"])

    all_builders = annoy_builders(raw["ANNOY_ARGS"], run_annoy) + \
        hk_means_tree_builders(raw["HKM_TREE_ARGS"], run_hk_means_tree) + \
        hnswg_builders(raw["HNSWG_ARGS"], run_hnswg) + \
        ivfflat_builders(raw["IVFFLAT_ARGS"], run_ivfflat) + \
        lccs_lsh_builders(raw["LCCS_LSH_ARGS"], run_lccs_lsh) + \
        ls_list_builders(raw["LSL_LSH_ARGS"], run_ls_list, min_val, max_val) + \
        multiprobe_builders(raw["MP_LSH_ARGS"], run_multiprobe) + \
        linear_scan_builders(run_linear_scan)

    return NNTestSetup(
        dim=dim,
        size=size,
        test_dist=dist,
        dist_margin=dist_margin,
        min_val=min_val,
        max_val=max_val,
        n_queries=n_queries,
        count_tc=count_tc,
        memory_tc=memory_tc,
        memory_unit=memory_unit,
        builders=all_builders
    )

def linear_scan_builders(run: bool) -> list[LinearScanBuilder]:
    if not run:
        print("Linear Scan skipped")
        return []
    print("Running Linear Scan")
    return [
        LinearScanBuilder()
    ]

def annoy_builders(raw, run: bool) -> list[AnnoyBuilder]:
    if not run or len(raw) == 0:
        print("Annoy skipped")
        return []
    print("Running Annoy")
    return[ AnnoyBuilder(
                tree_count=entry["trees"],
                max_leaf_size=entry["leaf_size"],
                search_leaves=entry["probes"],
            )
        for entry in raw]


def hk_means_tree_builders(raw, run: bool) -> list[HKMeansTreeBuilder]:
    if not run or len(raw) == 0:
        print("HKM-Tree skipped")
        return []
    print("Running HKM-Tree")
    return [
        HKMeansTreeBuilder(
            tree_degree=entry["degree"],
            leaf_size=entry["leaf_size"],
            search_leaves=entry["probes"]
        )
        for entry in raw]

def hnswg_builders(raw, run: bool) -> list[HNSWGBuilder]:
    if not run or len(raw) == 0:
        print("HNSWG skipped")
        return []
    print("Running HNSWG")
    return [
        HNSWGBuilder(
            M=entry["M"],
            ef=entry["ef"],
            efConstruction=entry["ef_con"]
        )
        for entry in raw]

def ivfflat_builders(raw, run: bool) -> list[IVFFlatBuilder]:
    if not run or len(raw) == 0:
        print("IVFFlat skipped")
        return []
    print("Running IVFFlat")
    return [
        IVFFlatBuilder(
            num_clusters=entry["clusters"],
            search_clusters=entry["probes"]
        )
        for entry in raw]

def lccs_lsh_builders(raw, run: bool) -> list[LCCS_LSHBuilder]:
    if not run or len(raw) == 0:
        print("LCCS-LSH skipped")
        return []
    print("Running LCCS-LSH")
    return [
        LCCS_LSHBuilder(
            string_len=entry["k"],
            w=entry["w"],
            search_strings=entry["probes"]
        )
        for entry in raw]


def ls_list_builders(raw, run: bool, min_val: int, max_val: int) -> list[LSListBuilder]:
    if not run or len(raw) == 0:
        print("LSL-LSH skipped")
        return []
    print("Running LSL-LSH")
    return [
        LSListBuilder(
            list_count=entry["lists"],
            subspace_dim=entry["k"],
            w=entry["w"],
            search_candidates=entry["probes"],
            smallest_coord=min_val,
            largest_coord=max_val
        )
        for entry in raw]

def multiprobe_builders(raw, run: bool) -> list[MultiProbeBuilder]:
    if not run or len(raw) == 0:
        print("MP-LSH skipped")
        return []
    print("Running MP-LSH")
    return [
        MultiProbeBuilder(
            count_tables=entry["tables"],
            ampl_len=entry["k"],
            probes=entry["probes"],
            w=entry["w"]
        )
        for entry in raw]
