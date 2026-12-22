"""
Summary: Find the minimum path sum from the top of a triangle to its base,
moving to adjacent numbers in the row below.
Approach: Start from the bottom row and fold upward: each cell adds the
smaller of the two cells beneath it.
Complexity: O(n^2) time, O(n) space.
"""
from typing import List

class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        dp = triangle[-1][:]
        for row in range(len(triangle) - 2, -1, -1):
            for col in range(row + 1):
                dp[col] = triangle[row][col] + min(dp[col], dp[col + 1])
        return dp[0]

if __name__ == "__main__":
    s = Solution()
    assert s.minimumTotal([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11
    assert s.minimumTotal([[-10]]) == -10
    print("OK")
