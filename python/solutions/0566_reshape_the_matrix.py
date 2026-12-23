"""
Summary: Reshape a matrix to r-by-c in row-major order if the element count
matches, otherwise return it unchanged.
Approach: Flatten, check size, then slice into rows of length c.
Time: O(m*n). Space: O(m*n).
"""
from typing import List


class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        flat = [x for row in mat for x in row]
        if len(flat) != r * c:
            return mat
        return [flat[i * c:(i + 1) * c] for i in range(r)]


if __name__ == "__main__":
    s = Solution()
    assert s.matrixReshape([[1, 2], [3, 4]], 1, 4) == [[1, 2, 3, 4]]
    assert s.matrixReshape([[1, 2], [3, 4]], 2, 4) == [[1, 2], [3, 4]]
    print("OK")
