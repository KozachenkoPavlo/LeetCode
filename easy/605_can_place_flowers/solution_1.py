class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        result = 0
        sequence = 1

        for i in flowerbed:
            if i == 1:
                result += ((sequence - 1) // 2)
                sequence = 0
            else:
                sequence += 1

        result += (sequence // 2)

        return result >= n