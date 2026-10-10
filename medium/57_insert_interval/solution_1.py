import bisect


class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        index = bisect.bisect_left(intervals, newInterval[0], key=lambda x: x[0])

        while index > 0 and newInterval[0] <= intervals[index - 1][1]:
            index -= 1
            newInterval[0] = min(intervals[index][0], newInterval[0])
            newInterval[1] = max(intervals[index][1], newInterval[1])
            del intervals[index]

        while index < len(intervals) and newInterval[1] >= intervals[index][0]:
            newInterval[0] = min(intervals[index][0], newInterval[0])
            newInterval[1] = max(intervals[index][1], newInterval[1])
            del intervals[index]

        intervals.insert(index, newInterval)

        return intervals
