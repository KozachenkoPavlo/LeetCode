class Solution:
    # Time: O(N ** 2)
    # Space: O(1)
    def countSubstrings(self, s: str) -> int:
        def count_palindromes(l: int, r: int) -> int:
            count = 0

            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

            return count

        result = 0

        for i in range(len(s)):
            result += count_palindromes(i, i)
            result += count_palindromes(i, i + 1)

        return result
