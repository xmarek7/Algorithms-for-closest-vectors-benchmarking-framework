from math import floor, log2

from real.algorithms.lsh.lsh_functions.p_stable import ProjectionResult

ZOrder = int
CellIndex = list[int]

class ZOrderCalculator:
    def __init__(self, w: int, u: int, lower_bound: float, dim: int) -> None:
        """
        :param w: size of the cell
        :param u: number of cells
        :param lower_bound: lowest possible value for the projection
        :param dim: dimensionality of the projection
        """
        self.cell_size_w = w
        self.cell_count_u = u
        self.single_bitlen = int(log2(self.cell_count_u))
        self.lower_bound = lower_bound
        self.dim = dim
        self.total_bitlen = self.single_bitlen * self.dim



    def z_order(self, proj: ProjectionResult) -> ZOrder:
        cells = self._cell(proj)
        return self._binary_reverse(self._interleave_strings(cells))

    def _interleave_strings(self, cells: list[int]) -> ZOrder:
        """
        the cells list is destroyed during the process
        """
        z_order = 0
        for i in range(self.single_bitlen):
            for j in range(len(cells)):
                z_order <<= 1
                z_order += cells[j] % 2
                cells[j] >>= 1
        return z_order

    def _binary_reverse(self, num: int) -> int:
        """
        Reverses the number in the binary representation
        :param num: number to reverse
        """
        rev = 0
        for i in range(self.total_bitlen):
            rev <<= 1
            rev += num % 2
            num >>= 1
        return rev

    def _cell(self, proj: ProjectionResult) -> CellIndex:
        """
        Find into which cell of the imposed hypergrid the proj belongs to
        Each item in list is a cell index (from 0 to self.cell_count_u - 1) in a corresponding dimensions
        """
        cells = []
        for dim_i in range(self.dim):
            cell_x = (proj[dim_i] - self.lower_bound) / self.cell_size_w
            cell_i = floor(cell_x)
            assert 0 <= cell_i < self.cell_count_u  #  verify that the value really is in a cell
            cells.append(cell_i)
        return cells

    def llcp(self, a: ZOrder, b: ZOrder) -> int:
        """
        Length of the longest common prefix
        """
        diff = (a ^ b) & ((1 << self.total_bitlen) - 1)
        return self.total_bitlen if diff == 0 else self.total_bitlen - diff.bit_length()
