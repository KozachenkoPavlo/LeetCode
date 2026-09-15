class Solution:
    # Time: O(N ** 2)
    # Space: O(1)
    def countSubstrings(self, s: str) -> int:
        def is_valid(l: int, r: int) -> bool:
            if l < 0 or l >= len(s) or r < 0 or r >= len(s) or l > r:
                return False

            return s[l] == s[r]

        result = 0

        for i in range(len(s)):
            l, r = i, i

            while is_valid(l, r):
                result += 1
                l -= 1
                r += 1

            l, r = i, i + 1

            while is_valid(l, r):
                result += 1
                l -= 1
                r += 1

        return result
