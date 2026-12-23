"""
The k points nearest the origin.
Approach: bounded max-heap of squared distances (negated for heapq).
Time: O(n log k). Space: O(k).
"""
import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            d = x * x + y * y
            if len(heap) < k:
                heapq.heappush(heap, (-d, x, y))
            elif d < -heap[0][0]:
                heapq.heapreplace(heap, (-d, x, y))
        return [[x, y] for _, x, y in heap]


if __name__ == "__main__":
    sol = Solution()
    assert sol.kClosest([[1, 3], [-2, 2]], 1) == [[-2, 2]]
    assert sorted(sol.kClosest([[3, 3], [5, -1], [-2, 4]], 2)) == [[-2, 4], [3, 3]]
    print("OK")
