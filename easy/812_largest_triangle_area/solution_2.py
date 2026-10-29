class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:
        def get_area(a, b, c) -> float:
            x1, y1 = a[0], a[1]
            x2, y2 = b[0], b[1]
            x3, y3 = c[0], c[1]

            return .5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))

        result = 0

        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                for k in range(j + 1, len(points)):
                    result = max(result, get_area(points[i], points[j], points[k]))

        return result