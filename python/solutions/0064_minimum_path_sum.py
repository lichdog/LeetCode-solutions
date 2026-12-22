"""
Summary: Move only right or down through a grid of non-negative values to
minimise the sum of visited cells.
Approach: Rolling-row DP: each cell adds its value to the cheaper of the
best sums from above and from the left.
Complexity: O(mn) time, O(n) space.
"""
from typing import List

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        dp = [float("inf")] * n
        dp[0] = 0
        for row in grid:
            for j, val in enumerate(row):
                if j > 0:
                    dp[j] = min(dp[j], dp[j - 1])
                dp[j] += val
        return dp[-1]

if __name__ == "__main__":
    s = Solution()
    assert s.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert s.minPathSum([[1, 2, 3], [4, 5, 6]]) == 12
    print("OK")
