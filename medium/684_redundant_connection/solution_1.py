from typing import List


class Solution:
    # Time: O(N)
    # Space: O(N)
    # N - Nodes
    # TODO: Figure out how this code works
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parents = [i for i in range(n + 1)]
        rank = [1] * (n + 1)

        def find(node: int):
            if node != parents[node]:
                parents[node] = find(parents[node])

            return parents[node]

        def union(node1: int, node2: int):
            p1, p2 = find(node1), find(node2)

            if p1 == p2:
                return False

            if rank[p1] > rank[p2]:
                parents[p2] = p1
                rank[p1] += rank[p2]
            else:
                parents[p1] = p2
                rank[p2] += rank[p1]

            return True

        for node1, node2 in edges:
            if not union(node1, node2):
                return [node1, node2]

        return [0, 0]
