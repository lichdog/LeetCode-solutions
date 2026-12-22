"""
Whether a target occurs in a matrix whose rows and columns are
each sorted in ascending order.
Approach: start at the top-right corner; too big means move left,
too small means move down, discarding a row or column each step.
Time: O(m + n). Space: O(1).
"""
from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        row, col = 0, len(matrix[0]) - 1
        while row < len(matrix) and col >= 0:
            value = matrix[row][col]
            if value == target:
                return True
            if value > target:
                col -= 1
            else:
                row += 1
        return False


if __name__ == "__main__":
    sol = Solution()
    matrix = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22],
              [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
    assert sol.searchMatrix(matrix, 5) is True
    assert sol.searchMatrix(matrix, 20) is False
    print("OK")
