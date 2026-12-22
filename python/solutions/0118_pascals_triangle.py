"""
Build the first numRows rows of Pascal's triangle.
Approach: each row starts and ends with 1; interior entries are the
sum of the two entries above them in the previous row.
Time: O(numRows^2). Space: O(numRows^2) for the output.
"""
from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        rows = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
            rows.append(row)
        return rows


if __name__ == "__main__":
    sol = Solution()
    assert sol.generate(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert sol.generate(1) == [[1]]
    print("OK")
