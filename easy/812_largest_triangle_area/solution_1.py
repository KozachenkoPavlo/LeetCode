class Solution:
    def largestTriangleArea(self, points: list[list[int]]) -> float:
        def get_distance(point_1, point_2) -> float:
            x1, y1 = point_1[0], point_1[1]
            x2, y2 = point_2[0], point_2[1]

            return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5

        def get_area(a, b, c) -> float:
            ab = get_distance(a, b)
            bc = get_distance(b, c)
            ca = get_distance(c, a)

            p = (ab + bc + ca) / 2

            return abs(p * (p - ab) * (p - bc) * (p - ca)) ** .5

        result = 0

        for i in range(len(points)):
            a = points[i]
            for j in range(i + 1, len(points)):
                b = points[j]
                for k in range(j + 1, len(points)):
                    c = points[k]

                    result = max(result, get_area(a, b, c))

        return result
