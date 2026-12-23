"""
Minimum sum of a path from the top row to the bottom moving down or
diagonally down.
Approach: DP row by row, each cell adding the best of the three cells
above it.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        prev = matrix[0][:]
        n = len(matrix)
        for i in range(1, n):
            cur = []
            for j in range(n):
                best = prev[j]
                if j:
                    best = min(best, prev[j-1])
                if j < n-1:
                    best = min(best, prev[j+1])
                cur.append(matrix[i][j] + best)
            prev = cur
        return min(prev)


if __name__ == "__main__":
    s = Solution()
    assert s.minFallingPathSum([[2,1,3],[6,5,4],[7,8,9]]) == 13
    assert s.minFallingPathSum([[-19,57],[-40,-5]]) == -59
    print("OK")
