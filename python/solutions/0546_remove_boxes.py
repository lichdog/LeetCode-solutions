"""
Summary: Removing a group of k equal adjacent boxes scores k*k; boxes close
the gap. Maximise the total score.
Approach: Interval DP with an extra count of same-coloured boxes attached to
the left end, trying merging with a matching box inside the interval.
Time: O(n^4). Space: O(n^3).
"""
from functools import lru_cache
from typing import List


class Solution:
    def removeBoxes(self, boxes: List[int]) -> int:
        @lru_cache(maxsize=None)
        def dp(i, j, k):
            if i > j:
                return 0
            while i < j and boxes[j] == boxes[j - 1]:
                j -= 1
                k += 1
            best = dp(i, j - 1, 0) + (k + 1) ** 2
            for m in range(i, j):
                if boxes[m] == boxes[j]:
                    best = max(best, dp(i, m, k + 1) + dp(m + 1, j - 1, 0))
            return best

        return dp(0, len(boxes) - 1, 0)


if __name__ == "__main__":
    s = Solution()
    assert s.removeBoxes([1, 3, 2, 2, 2, 3, 4, 3, 1]) == 23
    assert s.removeBoxes([1, 1, 1]) == 9
    assert s.removeBoxes([1]) == 1
    print("OK")
