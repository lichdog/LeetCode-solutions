"""
Whether every descending diagonal is constant.
Approach: compare each cell with its upper-left neighbour.
Time: O(mn). Space: O(1).
"""
from typing import List
class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        return all(matrix[i][j]==matrix[i-1][j-1] for i in range(1,len(matrix)) for j in range(1,len(matrix[0])))
if __name__=="__main__":
    s=Solution()
    assert s.isToeplitzMatrix([[1,2,3,4],[5,1,2,3],[9,5,1,2]]) is True
    assert s.isToeplitzMatrix([[1,2],[2,2]]) is False
    print("OK")
