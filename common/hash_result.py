class ProjectionResult:
    """
    In Python, lists cannot be used as dictionary keys, but we need to use the result of amplified hash
    as a key. Therefore, we implement this wrapper class
    """
    def __init__(self, values: list[float]) -> None:
        self.values = values
        self._hash = hash(tuple(values))

    def __eq__(self, other: "ProjectionResult") -> bool:
        return self.values == other.values

    def __hash__(self) -> int:
        return hash(self._hash)

    def __getitem__(self, index: int) -> float:
        return self.values[index]

    def __len__(self) -> int:
        return len(self.values)

    def __lt__(self, other):
        return self.values < other.values

    def __le__(self, other):
        return self.values <= other.values

    def __eq__(self, other):
        return self.values == other.values

    def __str__(self) -> str:
        return str(self.values)



class HashResult:
    """
    In Python, lists cannot be used as dictionary keys, but we need to use the result of amplified hash
    as a key. Therefore, we implement this wrapper class
    """
    def __init__(self, values: list[int]) -> None:
        self.values = values
        self._hash = hash(tuple(values))

    def __eq__(self, other: "HashResult") -> bool:
        return self.values == other.values

    def __hash__(self) -> int:
        return hash(self._hash)

    def __getitem__(self, index: int) -> int:
        return self.values[index]

    def __len__(self) -> int:
        return len(self.values)

    def __lt__(self, other):
        return self.values < other.values

    def __le__(self, other):
        return self.values <= other.values

    def __eq__(self, other):
        return self.values == other.values

    def __str__(self):
        return str(self.values)
