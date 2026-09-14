from bisect import bisect_left

max_palindrome = 10 ** 9
palindromes = {"odd": [], "even": []}

for v in range(1, 100000):
    s = str(v)
    s1 = s + s[-2::-1]
    s2 = s + s[::-1]

    for palindrome in [int(s1), int(s2)]:
        if palindrome < max_palindrome:
            if palindrome % 2 == 0:
                palindromes["even"].append(palindrome)
            else:
                palindromes["odd"].append(palindrome)

palindromes["even"].sort()
palindromes["odd"].sort()


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        result = 0

        for num in nums:
            if num % 2 == 0:
                p = palindromes["even"]
            else:
                p = palindromes["odd"]

            index = bisect_left(p, num)

            if index >= len(p):
                index = len(p) - 1

            result += min(abs(num - p[index]), abs(num - p[index - 1])) // 2

        return result
