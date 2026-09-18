class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minimum = nums[0]
        maximum = nums[0]
        result = nums[0]

        for num in nums[1:]:
            new_max = maximum * num
            new_min = minimum * num

            maximum = max(new_min, num, new_max)
            minimum = min(new_min, num, new_max)

            result = max(result, maximum)

        return result
