from functools import cache
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(nums):
                return 0

            return nums[i] + max(dfs(i + 2), dfs(i + 3))

        return max(dfs(0), dfs(1))