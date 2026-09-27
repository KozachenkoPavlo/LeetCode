class Solution:
    def countRotations(self, s: str, k: int) -> int:
        n = len(s)
        result = 0

        for j in range(n):
            score = 0

            for i in range(j, n + j - 1):
                score += 1 if s[i % n] == s[(i + 1) % n] else 0

            if score == k:
                result += 1

        return result
