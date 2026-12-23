"""
Largest overlap of 1s when one binary image is translated over another.
Approach: count offset vectors between every 1 in the first image and
every 1 in the second; the commonest offset is the best overlap.
Time: O(a*b). Space: O(a*b).
"""
from typing import List
from collections import Counter


class Solution:
    def largestOverlap(self, img1: List[List[int]],
                       img2: List[List[int]]) -> int:
        ones1 = [(i,j) for i,row in enumerate(img1)
                 for j,v in enumerate(row) if v]
        ones2 = [(i,j) for i,row in enumerate(img2)
                 for j,v in enumerate(row) if v]
        cnt = Counter((i2-i1, j2-j1) for i1,j1 in ones1 for i2,j2 in ones2)
        return max(cnt.values(), default=0)


if __name__ == "__main__":
    s = Solution()
    assert s.largestOverlap([[1,1,0],[0,1,0],[0,1,1]],
                            [[0,0,0],[0,1,1],[0,0,1]]) == 3
    assert s.largestOverlap([[1]], [[1]]) == 1
    assert s.largestOverlap([[0]], [[0]]) == 0
    print("OK")
