class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        visited = set()
        cell = [0, 0]

        while True:
            value = grid[cell[0]][cell[1]]
            visited.add((cell[0], cell[1]))

            if value == "R":
                cell_new = [cell[0], cell[1] + 1]
            elif value == "D":
                cell_new = [cell[0] + 1, cell[1]]
            elif value == "L":
                cell_new = [cell[0], cell[1] - 1]
            else:
                cell_new = [cell[0] - 1, cell[1]]

            if ((cell_new[0], cell_new[1]) in visited
                    or (0 > cell_new[0] or cell_new[0] >= len(grid))
                    or (0 > cell_new[1] or cell_new[1] >= len(grid[0]))):
                return cell
            else:
                cell = cell_new
