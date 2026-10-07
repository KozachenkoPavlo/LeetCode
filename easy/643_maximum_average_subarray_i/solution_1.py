class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        current = sum(nums[:k])
        result = current

        for i in range(len(nums) - k):
            current -= nums[i]
            current += nums[i + k]

            result = max(result, current)

        return result / k
