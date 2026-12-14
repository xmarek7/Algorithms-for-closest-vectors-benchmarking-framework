class TestSetup:
    def __init__(self, dim: int, dist: int, size: int, count_tc: int,  memory_tc: int, memory_unit: str):
        """
        :param dim: dimension of the tested vectors
        :param size: size of tested vector list(s)
        :param count_tc: number of used test cases (for runtime/compares)
        :param memory_tc: number of test cases used for memory usage testing
        :param memory_unit: unit used for displaying the measured memory usage ("", "k", "m", "g")
        """
        self.dim = dim
        self.size = size
        self.dist = dist
        self.count_tc = count_tc
        self.memory_tc = memory_tc
        self.memory_unit = TestSetup._memory_unit(memory_unit)
        self.mem_unit_str = memory_unit
        assert memory_tc <= count_tc
        self._path = f"dim_{self.dim}/size_{self.size}/dist_{self.dist}"


    @classmethod
    def _memory_unit(cls, unit: str) -> int:
        if unit == "":
            return 1
        elif unit.lower() == "k":
            return 2 ** 10
        elif unit.lower() == "m":
            return 2 ** 20
        elif unit.lower() == "g":
            return 2 ** 30
        raise ValueError("Invalid unit for memory measurements")

    def path(self) -> str:
        """
        Path for the test case/result files for this setup
        """
        return self._path

    def print_summary(self) -> None:
        print("RUNNING TESTS WITH FOLLOWING CONFIGURATION:")
        print(f"  Dim:  {self.dim:11d}")
        print(f"  Size: {self.size:11d}")
        print(f"  Dist: {self.dist:11d}")
        print(f"  Test cases count:")
        print(f"    - times:  {self.count_tc:5d}")
        print(f"    - memory: {self.memory_tc:5d} (measured in {self.mem_unit_str})")