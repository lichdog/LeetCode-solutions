"""
Minimum starting health to cross the dungeon moving only right/down,
never dropping to zero health.
Approach: DP backwards from the princess: each cell needs enough
health to survive its own value and still meet the cheaper of the
requirements of the cells to its right and below.
Time: O(m * n). Space: O(n).
"""
from typing import List


class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        m, n = len(dungeon), len(dungeon[0])
        need = [float("inf")] * (n + 1)
        need[n - 1] = 1
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                best_next = min(need[j], need[j + 1])
                need[j] = max(1, best_next - dungeon[i][j])
            need[n] = float("inf")
        return need[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.calculateMinimumHP([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]) == 7
    assert sol.calculateMinimumHP([[0]]) == 1
    print("OK")
