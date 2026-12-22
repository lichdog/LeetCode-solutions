"""
Summary: Count right/down paths from the top-left to bottom-right of a grid
where some cells are blocked.
Approach: Rolling-row DP summing path counts from above and left, zeroing
blocked cells.
Complexity: O(mn) time, O(n) space.
"""
from typing import List

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        n = len(obstacleGrid[0])
        dp = [0] * n
        dp[0] = 1
        for row in obstacleGrid:
            for j, blocked in enumerate(row):
                if blocked:
                    dp[j] = 0
                elif j > 0:
                    dp[j] += dp[j - 1]
        return dp[-1]

if __name__ == "__main__":
    s = Solution()
    assert s.uniquePathsWithObstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert s.uniquePathsWithObstacles([[0, 1], [0, 0]]) == 1
    print("OK")
