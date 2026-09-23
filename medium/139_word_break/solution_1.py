from functools import cache


class Solution:
    # Time: O(N * N * M)
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        @cache
        def dfs(i: int):
            if i == len(s):
                return True

            result = False

            for word in wordDict:
                if word == s[i:i + len(word)]:
                    if dfs(i + len(word)):
                        result = True

            return result

        return dfs(0)
