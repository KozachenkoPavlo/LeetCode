class Solution:
    def minDeletions(self, nums: list[int]) -> int:
        result = 0

        for index in range(1, len(nums)):
            if nums[index - 1] == nums[index]:
                result += 1

        return result
