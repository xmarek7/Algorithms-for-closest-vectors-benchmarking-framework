from heapq import heapify, heappush, heappop, heappush_max, heappop_max
from typing import TypeVar, Generic

T = TypeVar('T')

class QueueItem(Generic[T]):
    def __init__(self, value: float, item: T) -> None:
        self.value = value
        self.item = item

    def __lt__(self, other: "QueueItem") -> bool:
        return self.value < other.value

    def __str__(self) -> str:
        return str(self.value)


class Queue(Generic[T]):
    def __init__(self) -> None:
        self.heap = []

    def push(self, val: float, item: T) -> None:
        raise NotImplementedError("abstract method")

    def pop(self) -> T:
        raise NotImplementedError("abstract method")

    def pop_val(self) -> tuple[float, T]:
        raise NotImplementedError("abstract method")

    def view_top(self) -> T:
        return self.heap[0].item

    def __len__(self) -> int:
        return len(self.heap)

    def items(self) -> list[T]:
        return [qi.item for qi in self.heap]

    def __str__(self) -> str:
        return str(self.heap)


class MinQueue(Queue, Generic[T]):
    def push(self, val: float, item: T) -> None:
        heappush(self.heap, QueueItem(val, item))

    def pop(self) -> T:
        return heappop(self.heap).item

    def pop_val(self) -> tuple[float, T]:
        popped = heappop(self.heap)
        return popped.value, popped.item


class MaxQueue(Queue, Generic[T]):
    def push(self, val: float, item: T) -> None:
        heappush_max(self.heap, QueueItem(val, item))

    def pop(self) -> T:
        return heappop_max(self.heap).item

    def pop_val(self) -> tuple[float, T]:
        popped = heappop_max(self.heap)
        return popped.value, popped.item




