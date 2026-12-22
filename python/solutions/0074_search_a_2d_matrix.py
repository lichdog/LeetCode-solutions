"""
74. Search a 2D Matrix (Medium) - Binary Search
Summary: Search target in matrix whose rows are sorted and each row
starts after previous row ends.
Approach: Treat matrix as flat sorted array of m*n, binary search
index, map to (row, col) via divmod.
Complexity: O(log(m*n)) time, O(1) space.
"""
from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        lo, hi = 0, rows * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            v = matrix[mid // cols][mid % cols]
            if v == target:
                return True
            if v < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return False

if __name__ == "__main__":
    s = Solution()
    m = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
    assert s.searchMatrix(m, 3) is True
    assert s.searchMatrix(m, 13) is False
    print("OK")
