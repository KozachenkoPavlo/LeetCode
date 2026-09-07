from functools import cache
from typing import List


class Solution:
    # Time: O(2**N), but because of @cache it is O(N)
    # Space: O(N), because of recursion stack
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(cost):
                return 0

            return cost[i] + min(dfs(i + 1), dfs(i + 2))

        return min(dfs(0), dfs(1))
