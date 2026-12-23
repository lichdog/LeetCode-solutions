"""
Flip any rows/columns of a binary matrix to maximise the sum of rows
read as binary numbers.
Approach: flip rows starting with 0; then flip any column where zeros
outnumber ones.
Time: O(r*c). Space: O(1) besides input copy.
"""
from typing import List


class Solution:
    def matrixScore(self, grid: List[List[int]]) -> int:
        grid = [row[:] for row in grid]
        r, c = len(grid), len(grid[0])
        for i in range(r):
            if grid[i][0] == 0:
                grid[i] = [1-x for x in grid[i]]
        ans = 0
        for j in range(c):
            ones = sum(grid[i][j] for i in range(r))
            ans += max(ones, r-ones) << (c-1-j)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.matrixScore([[0,0,1,1],[1,0,1,0],[1,1,0,0]]) == 39
    assert s.matrixScore([[0,1],[1,1]]) == 5
    print("OK")
