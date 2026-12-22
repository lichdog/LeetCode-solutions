"""
Answer many rectangle-sum queries over a fixed matrix.
Approach: 2D prefix sums with inclusion-exclusion per query.
Time: O(rows * cols) build, O(1) per query. Space: O(rows * cols).
"""
from typing import List


class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0]) if matrix else 0
        self.prefix = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            row_sum = 0
            for c in range(cols):
                row_sum += matrix[r][c]
                self.prefix[r + 1][c + 1] = self.prefix[r][c + 1] + row_sum

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.prefix
        return (p[row2 + 1][col2 + 1] - p[row1][col2 + 1]
                - p[row2 + 1][col1] + p[row1][col1])


if __name__ == "__main__":
    matrix = NumMatrix([[3, 0, 1, 4, 2],
                        [5, 6, 3, 2, 1],
                        [1, 2, 0, 1, 5],
                        [4, 1, 0, 1, 7],
                        [1, 0, 3, 0, 5]])
    assert matrix.sumRegion(2, 1, 4, 3) == 8
    assert matrix.sumRegion(1, 1, 2, 2) == 11
    assert matrix.sumRegion(1, 2, 2, 4) == 12
    print("OK")
