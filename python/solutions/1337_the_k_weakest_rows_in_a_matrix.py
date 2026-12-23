"""
Indices of the k weakest rows: fewer soldiers first, ties by smaller index.
Soldiers (1s) precede civilians (0s) in each row.
Approach: count ones per row and take the k smallest (count, index) via heap.
Time: O(mn + m log k). Space: O(m).
"""
import heapq
from typing import List


class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:
        scored = [(sum(row), i) for i, row in enumerate(mat)]
        return [i for _, i in heapq.nsmallest(k, scored)]


if __name__ == "__main__":
    s = Solution()
    assert s.kWeakestRows([[1, 1, 0, 0, 0], [1, 1, 1, 1, 0], [1, 0, 0, 0, 0],
                           [1, 1, 0, 0, 0], [1, 1, 1, 1, 1]], 3) == [2, 0, 3]
    assert s.kWeakestRows([[1, 0, 0, 0], [1, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0]], 2) == [0, 2]
    print("OK")
