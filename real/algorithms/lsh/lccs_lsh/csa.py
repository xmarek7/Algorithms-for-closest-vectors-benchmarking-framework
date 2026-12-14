from common.hash_result import HashResult
from common.queue import MaxQueue


def rot(string: HashResult, i: int) -> HashResult:
    return HashResult(string.values[i:] + string.values[:i])


def lcp(a: HashResult, b: HashResult) -> int:
    """Length of the longest common prefix of two equal-length sequences."""
    n = len(a)
    k = 0
    while k < n and a[k] == b[k]:
        k += 1
    return k



class CircularShiftArray:
    def __init__(self, strings: list[HashResult]):
        self.strings = strings
        self.n = len(self.strings) # number of strings
        self.m = len(self.strings[0]) #length of strings
        self.rotated_strings = [
            [rot(self.strings[i], rot_i) for i in range(self.n)] for rot_i in range(self.m)
        ] # precompute rotations for all strings to prevent repeated reversions for each string
        self._build()

    # ------------------------------------------------------------------
    # Algorithm 1: build sorted indices I_i and next links N_i
    # ------------------------------------------------------------------
    def _build(self):
        self.I = [sorted(range(self.n), key=lambda str_i, i=rot_i: self.rotated_strings[i][str_i])
                  for rot_i in range(self.m)]

        self.N = []
        for i in range(self.m):
            nxt = self.I[(i + 1) % self.m]
            pos = [0] * self.n                      # pos[string id] in next sorted index
            for p, idx in enumerate(nxt):
                pos[idx] = p
            self.N.append([pos[idx] for idx in self.I[i]])

    # ------------------------------------------------------------------
    # Binary search on I_i: largest position p in [lo, hi] such that
    # shift(T[I_i[p]], i) <= qr.  Returns lo-1 if no such position.
    # ------------------------------------------------------------------
    def binary_search(self, rot_i: int, qr: HashResult, low: int, high: int) -> int:
        Ii = self.I[rot_i]
        res = low - 1
        while low <= high:
            mid = (low + high) // 2
            if self.rotated_strings[rot_i][Ii[mid]] <= qr:
                res = mid
                low = mid + 1
            else:
                high = mid - 1
        return res

    # ------------------------------------------------------------------
    # Algorithm 2: k-LCCS search
    # Returns up to k (string_index, |LCCS|) pairs in non-increasing order
    # of |LCCS(T[string_index], q)|.
    # ------------------------------------------------------------------
    def search(self, q: HashResult, count_best: int = 1) -> list[tuple[int, int]]:
        if len(q) != self.m:
            raise ValueError("query must have length %d" % self.m)
        count_best = min(count_best, self.n)
        q_rotations = [rot(q, i) for i in range(self.m)]

        def at(rot_i, p):
            return self.rotated_strings[rot_i][self.I[rot_i][p]]

        queue = MaxQueue()
        prev_l = prev_u = prev_lenl = prev_lenu = None

        for i in range(self.m):
            q_rotated = q_rotations[i]
            # Lemma 3.1 / Corollary 3.2: narrow the binary-search range using
            # the previous bounds, valid only when both bounds exist and both
            # share >= 1 leading character with the previous shifted query.
            if (i > 0 and prev_l >= 0 and prev_u < self.n
                    and prev_lenl >= 1 and prev_lenu >= 1):
                lo = self.N[i - 1][prev_l]
                hi = self.N[i - 1][prev_u] - 1
                l = self.binary_search(i, q_rotated, lo, hi)
            else:
                l = self.binary_search(i, q_rotated, 0, self.n - 1)
            u = l + 1
            lenl = lcp(at(i, l), q_rotated) if l >= 0 else 0
            lenu = lcp(at(i, u), q_rotated) if u < self.n else 0
            if l >= 0:
                queue.push(lenl, (lenl, i, l, -1))
            if u < self.n:
                queue.push(lenu, (lenu, i, u, +1))
            prev_l, prev_u, prev_lenl, prev_lenu = l, u, lenl, lenu

        out, seen = [], set()
        while len(out) < count_best and len(queue) > 0:
            dst, i, p, d = queue.pop()
            idx = self.I[i][p]
            if idx not in seen:
                seen.add(idx)
                out.append((idx, dst))
            np_ = p + d
            if 0 <= np_ < self.n:
                dist = lcp(at(i, np_), q_rotations[i])
                queue.push(dist, (dist, i, np_, d) )
        return out

    def indices_to_string(self, results: list[tuple[int, int]]) -> list[HashResult]:
        return [self.strings[i] for i, _ in results]

