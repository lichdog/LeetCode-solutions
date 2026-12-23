"""
Pick one cell per row, never in the same column as the row above,
minimising the total.
Approach: DP row by row; each cell adds the best previous-row value
outside its column, found from the smallest two values of that row.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def minFallingPathSum(self, grid: List[List[int]]) -> int:
        prev = grid[0][:]
        for row in grid[1:]:
            smallest = sorted(range(len(prev)), key=lambda j: prev[j])[:2]
            cur = []
            for j, value in enumerate(row):
                best_prev = prev[smallest[0]] if smallest[0] != j \
                    else prev[smallest[1]]
                cur.append(value + best_prev)
            prev = cur
        return min(prev)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minFallingPathSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 13
    assert sol.minFallingPathSum([[7]]) == 7
    print("OK")
