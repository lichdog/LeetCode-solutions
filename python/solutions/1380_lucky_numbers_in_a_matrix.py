"""
Numbers that are the minimum of their row and maximum of their column.
Approach: precompute row minima and column maxima, then intersect.
Time: O(mn). Space: O(m + n).
"""
from typing import List


class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        row_min = [min(row) for row in matrix]
        col_max = [max(col) for col in zip(*matrix)]
        return [x for i, row in enumerate(matrix) for j, x in enumerate(row)
                if x == row_min[i] and x == col_max[j]]


if __name__ == "__main__":
    s = Solution()
    assert s.luckyNumbers([[3, 7, 8], [9, 11, 13], [15, 16, 17]]) == [15]
    assert s.luckyNumbers([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]) == [12]
    assert s.luckyNumbers([[7, 8], [1, 2]]) == [7]
    print("OK")
