class Solution:
    def countGoodRotations(self, nums: list[int]) -> int:
        n = len(nums)
        part_1 = sum(nums[:n // 2])
        part_2 = sum(nums[n // 2:])

        result = 0

        for i in range(n // 2):
            part_1 -= nums[i]
            part_1 += nums[(n // 2 + i) % n]
            part_2 -= nums[(n // 2 + i) % n]
            part_2 += nums[i]

            if part_1 != part_2:
                result += 1

        return result
