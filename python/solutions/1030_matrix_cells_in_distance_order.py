"""
All cells sorted by Manhattan distance from the centre cell.
Approach: generate every cell and sort by distance.
Time: O(rows * cols log(rows * cols)). Space: O(rows * cols).
"""
from typing import List


class Solution:
    def allCellsDistOrder(self, rows: int, cols: int, rCenter: int, cCenter: int) -> List[List[int]]:
        cells = [[r, c] for r in range(rows) for c in range(cols)]
        cells.sort(key=lambda cell: abs(cell[0] - rCenter) + abs(cell[1] - cCenter))
        return cells


if __name__ == "__main__":
    sol = Solution()
    assert sol.allCellsDistOrder(1, 2, 0, 0) == [[0, 0], [0, 1]]
    result = sol.allCellsDistOrder(2, 2, 0, 1)
    assert result[0] == [0, 1] and sorted(result) == [[0, 0], [0, 1], [1, 0], [1, 1]]
    dists = [abs(r - 0) + abs(c - 1) for r, c in result]
    assert dists == sorted(dists)
    result = sol.allCellsDistOrder(2, 3, 1, 2)
    dists = [abs(r - 1) + abs(c - 2) for r, c in result]
    assert dists == sorted(dists) and len(result) == 6
    print("OK")
