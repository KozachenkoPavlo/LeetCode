class Solution:
    # Time: O(N)
    # Space: O(N)
    # N : len(intervals)
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        n = len(intervals)
        start = sorted([intervals[i][0] for i in range(n)])
        end = sorted([intervals[i][1] for i in range(n)])
        i, j = 0, 0
        result = 0
        current_started = 0

        while i < n:
            if start[i] <= end[j]:
                i += 1
                result += current_started
                current_started += 1
            else:
                j += 1
                current_started -= 1

        return result
