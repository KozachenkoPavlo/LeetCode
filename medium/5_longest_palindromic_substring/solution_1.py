class Solution:
    def longestPalindrome(self, s: str) -> str:
        def is_equal(l: int, r: int):
            if l >= len(s) or l < 0 or r >= len(s) or r < 0:
                return False

            if s[l] == s[r]:
                return True

            return False

        def get_longer_palindrome(l: int, r: int, result: tuple[int, int]) -> tuple[int, int]:
            res = None

            while is_equal(l, r):
                res = (l, r)
                l -= 1
                r += 1

            if res is not None and result[1] - result[0] < res[1] - res[0]:
                return res

            return result

        result = (0, 0)

        for i in range(1, len(s)):
            result = get_longer_palindrome(i - 1, i + 1, result)
            result = get_longer_palindrome(i - 1, i, result)

        return s[result[0]:result[1] + 1]
