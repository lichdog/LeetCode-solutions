"""
Sort each top-left-to-bottom-right diagonal of a matrix ascending.
Approach: group cells by (row - col), sort each group, write back.
Time: O(mn log min(m,n)). Space: O(mn).
"""
from collections import defaultdict
from typing import List


class Solution:
    def diagonalSort(self, mat: List[List[int]]) -> List[List[int]]:
        diag = defaultdict(list)
        for i, row in enumerate(mat):
            for j, x in enumerate(row):
                diag[i - j].append(x)
        for v in diag.values():
            v.sort(reverse=True)
        for i, row in enumerate(mat):
            for j in range(len(row)):
                row[j] = diag[i - j].pop()
        return mat


if __name__ == "__main__":
    s = Solution()
    assert s.diagonalSort([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]) == [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]]
    assert s.diagonalSort([[11, 25, 66, 1, 69, 7], [23, 55, 17, 45, 15, 52], [75, 31, 36, 44, 58, 8],
                            [22, 27, 33, 25, 68, 4], [84, 28, 14, 11, 5, 50]]) == [
        [5, 17, 4, 1, 52, 7], [11, 11, 25, 45, 8, 69], [14, 23, 25, 44, 58, 15],
        [22, 27, 31, 36, 50, 66], [84, 28, 75, 33, 55, 68]]
    print("OK")
