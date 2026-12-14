class PerturbationSet:
    def __init__(self, indices: list[int], curr_max_: int, max_i: int) -> None:
        self.indices = indices
        self.curr_max = curr_max_
        self.max_i = max_i

    def __getitem__(self, index: int) -> int:
        return self.indices[index]

    def shift(self, max_val: int) -> "PerturbationSet | None":
        if self.curr_max + 1 >= max_val:
            return None
        new_indices = self.indices.copy()
        new_indices[self.max_i] = self.curr_max + 1
        return PerturbationSet(new_indices, self.curr_max + 1, self.max_i)

    def expand(self, max_val: int) -> "PerturbationSet | None":
        if self.curr_max + 1>= max_val:
            return None
        return PerturbationSet(self.indices + [self.curr_max + 1], self.curr_max + 1, len(self.indices))


    def valid_indices(self, max_val: int) -> bool:
        """
        Valid  - does not contain inverse indices (i.e. two entries in distances, that have the same index but different delta)

        :return:
        """
        contained = set()
        for i in self.indices:
            contained.add(i)
            if max_val - i in contained:
                return False
        return True

