"""
Count negatives in a matrix whose rows and columns are non-increasing.
Approach: staircase from the bottom-left corner.
Time: O(m + n). Space: O(1).
"""
from typing import List


class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        i, j, count = m - 1, 0, 0
        while i >= 0 and j < n:
            if grid[i][j] < 0:
                count += n - j
                i -= 1
            else:
                j += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countNegatives([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]) == 8
    assert s.countNegatives([[3, 2], [1, 0]]) == 0
    print("OK")
