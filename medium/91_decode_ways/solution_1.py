from functools import cache


class Solution:
    def numDecodings(self, s: str) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(s):
                return 1

            result = 0
            c = s[i]

            if c != "0":
                result += dfs(i + 1)

            if i + 1 < len(s) and (c == "1" or (c == "2" and s[i + 1] in {"0", "1", "2", "3", "4", "5", "6"})):
                result += dfs(i + 2)

            return result

        return dfs(0)
