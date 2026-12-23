"""
Summary: Starting from an m-by-n zero matrix, each operation adds one to a
top-left sub-rectangle; count cells holding the maximum value.
Approach: The maximum region is the intersection of all rectangles, so its
size is min height times min width over the operations.
Time: O(len(ops)). Space: O(1).
"""
from typing import List


class Solution:
    def maxCount(self, m: int, n: int, ops: List[List[int]]) -> int:
        for a, b in ops:
            m = min(m, a)
            n = min(n, b)
        return m * n


if __name__ == "__main__":
    s = Solution()
    assert s.maxCount(3, 3, [[2, 2], [3, 3]]) == 4
    assert s.maxCount(3, 3, [[2, 2], [3, 3], [3, 3], [3, 3], [2, 2],
                             [3, 3], [3, 3], [3, 3], [2, 2], [3, 3],
                             [3, 3], [3, 3]]) == 4
    assert s.maxCount(3, 3, []) == 9
    print("OK")
