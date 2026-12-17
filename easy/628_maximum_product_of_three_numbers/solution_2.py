class Solution:
    # Time: O(N)
    # Space: O(N)
    def maximumProduct(self, nums: list[int]) -> int:
        max1 = float("-inf")
        max2 = float("-inf")
        max3 = float("-inf")
        min1 = float("inf")
        min2 = float("inf")

        for num in nums:
            if max1 < num:
                max1, max2, max3 = num, max1, max2
            elif max2 < num:
                max2, max3 = num, max2
            elif max3 < num:
                max3 = num

            if min1 > num:
                min1, min2 = num, min1
            elif min2 > num:
                min2 = num

        return max(max2 * max2 * max3, max1 * min1 * min2)

