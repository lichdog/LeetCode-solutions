"""
Shift every element of the grid k positions forward in row-major order,
wrapping around, and return the resulting grid.
Approach: flatten, rotate the flat list by k modulo the size, and
reshape into rows.
Time: O(m*n). Space: O(m*n).
"""
from typing import List


class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        flat = [x for row in grid for x in row]
        k %= len(flat)
        if k:
            flat = flat[-k:] + flat[:-k]
        return [flat[i * n:(i + 1) * n] for i in range(m)]


if __name__ == "__main__":
    sol = Solution()
    assert sol.shiftGrid([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1) == [
        [9, 1, 2], [3, 4, 5], [6, 7, 8]]
    assert sol.shiftGrid(
        [[3, 8, 1, 9], [19, 7, 2, 5], [4, 6, 11, 10], [12, 0, 21, 13]],
        4) == [[12, 0, 21, 13], [3, 8, 1, 9],
               [19, 7, 2, 5], [4, 6, 11, 10]]
    assert sol.shiftGrid([[1, 2, 3], [4, 5, 6]], 9) == [[4, 5, 6], [1, 2, 3]]
    print("OK")
