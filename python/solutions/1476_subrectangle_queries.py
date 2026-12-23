"""
Support overwriting a subrectangle with a value and point queries.
Approach: apply updates directly to the stored grid.
Time: O(area) per update, O(1) per query. Space: O(mn).
"""
from typing import List


class SubrectangleQueries:
    def __init__(self, rectangle: List[List[int]]):
        self.grid = [row[:] for row in rectangle]

    def updateSubrectangle(self, row1: int, col1: int, row2: int, col2: int, newValue: int) -> None:
        for i in range(row1, row2 + 1):
            for j in range(col1, col2 + 1):
                self.grid[i][j] = newValue

    def getValue(self, row: int, col: int) -> int:
        return self.grid[row][col]


if __name__ == "__main__":
    q = SubrectangleQueries([[1, 2, 1], [4, 3, 4], [3, 2, 1], [1, 1, 1]])
    assert q.getValue(0, 2) == 1
    q.updateSubrectangle(0, 0, 3, 2, 5)
    assert q.getValue(0, 2) == 5
    assert q.getValue(3, 1) == 5
    q.updateSubrectangle(3, 0, 3, 2, 10)
    assert q.getValue(3, 1) == 10
    assert q.getValue(0, 2) == 5
    print("OK")
