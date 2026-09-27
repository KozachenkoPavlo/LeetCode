class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        registry = [1] * len(nums)

        for i in range(len(nums) - 2, -1, -1):
            i_result = registry[i]

            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    i_result = max(i_result, registry[i] + registry[j])

            registry[i] = i_result

        return max(registry)
