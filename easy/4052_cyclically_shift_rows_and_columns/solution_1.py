class Solution:
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        for row, shift in zip(range(n), rowShift):
            grid[row] = grid[row][shift:] + grid[row][:shift]

        for col, shift in zip(range(n), colShift):
            original_col = [grid[i][col] for i in range(n)]
            new_col = original_col[shift:] + original_col[:shift]

            for i in range(n):
                grid[i][col] = new_col[i]

        return grid
