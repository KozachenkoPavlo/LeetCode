from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        rob_1 = 0
        rob_2 = 0

        for num in nums:
            temp = max(rob_1 + num, rob_2)
            rob_1 = rob_2
            rob_2 = temp

        return rob_2
