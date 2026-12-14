from enum import Enum
from random import seed
from hashlib import sha256

class VectorType(Enum):
    BINARY = 1
    INTEGER = 2
    REAL = 3

BYTES = 5

def set_seed(type: VectorType, dimension: int, size: int, dist: int, i: int) -> None:
    """
    :param type: type of the generated vectors
    :param dimension: dimension of the generated vectors
    :param i: index of the created test suite
    """
    hsh = sha256()
    hsh.update(_as_bytes(type.value))
    hsh.update(_as_bytes(dimension))
    hsh.update(_as_bytes(i))
    hsh.update(_as_bytes(dist))
    hsh.update(_as_bytes(size))
    seed(hsh.digest())

def _as_bytes(val: int) -> bytes:
    return val.to_bytes(BYTES)