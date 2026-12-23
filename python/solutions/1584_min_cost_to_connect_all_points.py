"""
Minimum cost to connect all points, edge cost = Manhattan distance.
Approach: Prim's algorithm with a heap, generating edges on the fly.
Time: O(n^2 log n). Space: O(n^2) heap worst case.
"""
import heapq
from typing import List


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        in_tree = [False] * n
        heap = [(0, 0)]
        total = taken = 0
        while taken < n:
            cost, u = heapq.heappop(heap)
            if in_tree[u]:
                continue
            in_tree[u] = True
            total += cost
            taken += 1
            for v in range(n):
                if not in_tree[v]:
                    d = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1])
                    heapq.heappush(heap, (d, v))
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.minCostConnectPoints([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) == 20
    assert s.minCostConnectPoints([[3, 12], [-2, 5], [-4, 1]]) == 18
    print("OK")
