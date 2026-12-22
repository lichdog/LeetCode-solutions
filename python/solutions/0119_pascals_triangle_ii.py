"""
Return the rowIndex-th (0-based) row of Pascal's triangle.
Approach: update a single row in place from right to left, so each
entry becomes the sum of itself and its left neighbour from the
previous row before either is overwritten.
Time: O(rowIndex^2). Space: O(rowIndex).
"""
from typing import List


class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        row = [1] * (rowIndex + 1)
        for i in range(2, rowIndex + 1):
            for j in range(i - 1, 0, -1):
                row[j] += row[j - 1]
        return row


if __name__ == "__main__":
    sol = Solution()
    assert sol.getRow(3) == [1, 3, 3, 1]
    assert sol.getRow(0) == [1]
    assert sol.getRow(1) == [1, 1]
    print("OK")
