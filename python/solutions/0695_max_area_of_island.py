"""
Largest 4-connected land component area.
Approach: flood fill each unvisited land cell.
Time: O(mn). Space: O(mn).
"""
from typing import List
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m,n=len(grid),len(grid[0]); seen=set(); best=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1 and (i,j) not in seen:
                    stack=[(i,j)]; seen.add((i,j)); area=0
                    while stack:
                        a,b=stack.pop(); area+=1
                        for da,db in ((1,0),(-1,0),(0,1),(0,-1)):
                            x,y=a+da,b+db
                            if 0<=x<m and 0<=y<n and grid[x][y]==1 and (x,y) not in seen:
                                seen.add((x,y)); stack.append((x,y))
                    best=max(best,area)
        return best
if __name__=="__main__":
    s=Solution()
    g=[[0,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,1,1,0,1,0,0,0,0,0,0,0,0],[0,1,0,0,1,1,0,0,1,0,1,0,0],[0,1,0,0,1,1,0,0,1,1,1,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0],[0,0,0,0,0,0,0,1,1,1,0,0,0],[0,0,0,0,0,0,0,1,1,0,0,0,0]]
    assert s.maxAreaOfIsland(g)==6
    assert s.maxAreaOfIsland([[0,0,0,0,0,0,0,0]])==0
    print("OK")
