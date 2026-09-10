from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        rob_1, rob_2 = 0, 0

        for num in nums[:-1]:
            temp = max(rob_1 + num, rob_2)
            rob_1 = rob_2
            rob_2 = temp

        result_1 = rob_2

        rob_1, rob_2 = 0, 0

        for num in nums[1:]:
            temp = max(rob_1 + num, rob_2)
            rob_1 = rob_2
            rob_2 = temp

        return max(result_1, rob_2)
