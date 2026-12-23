"""
Flip each row horizontally, then invert every bit.
Approach: reverse each row and map 0/1 to 1/0.
Time: O(r*c). Space: O(1) besides output.
"""
from typing import List


class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        return [[1-x for x in reversed(row)] for row in image]


if __name__ == "__main__":
    s = Solution()
    assert s.flipAndInvertImage([[1,1,0],[1,0,1],[0,0,0]]) == \
        [[1,0,0],[0,1,0],[1,1,1]]
    assert s.flipAndInvertImage(
        [[1,1,0,0],[1,0,0,1],[0,1,1,1],[1,0,1,0]]) == \
        [[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,1,0]]
    print("OK")
