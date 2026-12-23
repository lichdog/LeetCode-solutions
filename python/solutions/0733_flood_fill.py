"""
Recolour 4-connected region of starting pixel's colour.
Approach: stack DFS from start.
Time: O(mn). Space: O(mn).
"""
from typing import List
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        start=image[sr][sc]
        if start==color: return image
        m,n=len(image),len(image[0]); stack=[(sr,sc)]
        while stack:
            i,j=stack.pop()
            if not(0<=i<m and 0<=j<n) or image[i][j]!=start: continue
            image[i][j]=color
            stack += [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]
        return image
if __name__=="__main__":
    s=Solution()
    assert s.floodFill([[1,1,1],[1,1,0],[1,0,1]],1,1,2)==[[2,2,2],[2,2,0],[2,0,1]]
    assert s.floodFill([[0,0,0],[0,0,0]],0,0,0)==[[0,0,0],[0,0,0]]
    print("OK")
