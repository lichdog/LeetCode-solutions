"""
Transpose a matrix (rows become columns).
Approach: zip the rows together.
Time: O(r*c). Space: O(r*c).
"""
from typing import List


class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        return [list(col) for col in zip(*matrix)]


if __name__ == "__main__":
    s = Solution()
    assert s.transpose([[1,2,3],[4,5,6],[7,8,9]]) == \
        [[1,4,7],[2,5,8],[3,6,9]]
    assert s.transpose([[1,2,3],[4,5,6]]) == [[1,4],[2,5],[3,6]]
    print("OK")
