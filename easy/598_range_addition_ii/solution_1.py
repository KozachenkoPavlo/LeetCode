class Solution:
    def maxCount(self, m: int, n: int, ops: list[list[int]]) -> int:
        min_row, min_col = m, n

        for op in ops:
            min_row = min(min_row, op[0])
            min_col = min(min_col, op[1])

        return min_row * min_col
