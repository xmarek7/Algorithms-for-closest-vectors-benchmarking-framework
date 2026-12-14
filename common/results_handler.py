from pathlib import Path

from common.test_setup import TestSetup

Min = float
Max = float
Median = float
Avg = float

SERIES = 0
SINGLE_VAL = 1
ValType = int

class ResultsHandler:
    PATH_PREFIX = "test_files/results"
    def __init__(self, setup: TestSetup, vector_type: str) -> None:
        self.setup = setup
        assert vector_type in {"binary", "real"}
        self._directory_path = f"{vector_type}/{self.PATH_PREFIX}/{self.setup.path()}"

    def store_series(self, algo_name: str, algo_params: str, vals: list[float], val_name: str) -> None:
        self._save_all(f"{self._directory_path}/{algo_name}/{algo_params}/{val_name}.csv", vals)
        self._save_stats(self._summary_path(val_name), vals, algo_name, algo_params)

    def _save_stats(self, summary_path: str, times: list[float], algo_name: str, algo_params: str) -> None:
        min_, max_, med, avg = ResultsHandler._find_stats(times)
        with open(summary_path, "a") as f:
            f.write(f"{algo_name},{algo_params},{min_},{max_},{med},{avg}\n")

    def _save_all(self, filepath: str, vals: list[float]) -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w") as f:
            for time in vals:
                f.write(f"{time}\n")

    def store_value(self, algo_name: str, algo_params: str, val: int | float, val_name: str) -> None:
        """
        The format of summary is different here, hence the separate code
        """
        with open(self._summary_path(val_name), "a") as f:
            f.write(f"{algo_name},{algo_params},{val}\n")

    def expect_types(self, expected: list[tuple[str, ValType]] ) -> None:
        for val_name, val_type in expected:
            summary_path = self._summary_path(val_name)
            path = Path(summary_path)

            if path.exists():
                continue
            path.parent.mkdir(parents=True, exist_ok=True)

            with open(summary_path, "w") as f:
                if val_type == SERIES:
                    f.write("algo_name,params,min,max,median,avg\n")
                else:
                    f.write("algo_name,params,value\n")

    ##################
    # helper functions
    #################
    def _summary_path(self, type: str) -> str:
        return f"{self._directory_path}/summary_{type}.csv"

    @classmethod
    def _find_stats(cls, times: list[float]) -> tuple[Min, Max, Median, Avg]:
        sort = sorted(times)
        n = len(sort)
        mid = n // 2
        if n % 2 == 1:
            median = sort[mid]
        else:
            median = (sort[mid - 1] + sort[mid]) / 2

        return sort[0], sort[-1], median, sum(times) / len(times)





