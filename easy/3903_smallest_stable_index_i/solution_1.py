from typing import List


class Solution:
    # Time: O(N)
    # Space: O(N)
    # N: len(nums)
    def firstStableIndex(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if n == 0:
            return -1

        min_nums = [nums[-1]] * n

        for i in range(n - 2, -1, -1):
            min_nums[i] = min(min_nums[i + 1], nums[i])

        current_max = nums[0]

        for i in range(n):
            current_max = max(current_max, nums[i])

            if current_max - min_nums[i] <= k:
                return i

        return -1
