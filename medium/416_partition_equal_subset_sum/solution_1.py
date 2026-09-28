from functools import cache


class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False

        target = sum(nums) // 2

        @cache
        def dfs(current: int, index: int) -> bool:
            if current == target:
                return True

            if current > target or index >= len(nums):
                return False

            if dfs(current + nums[index], index + 1):
                return True

            if dfs(current, index + 1):
                return True

            return False

        return dfs(0, 0)
