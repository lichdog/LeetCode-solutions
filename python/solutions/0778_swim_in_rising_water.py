"""
Earliest time water level lets you swim from corner to corner.
Approach: Dijkstra where path cost is maximum elevation along it.
Time: O(n^2 log n). Space: O(n^2).
"""
import heapq
from typing import List
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n=len(grid); pq=[(grid[0][0],0,0)]; seen={(0,0)}
        while pq:
            t,i,j=heapq.heappop(pq)
            if i==j==n-1: return t
            for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=a<n and 0<=b<n and (a,b) not in seen:
                    seen.add((a,b)); heapq.heappush(pq,(max(t,grid[a][b]),a,b))
        return -1
if __name__=="__main__":
    s=Solution()
    assert s.swimInWater([[0,2],[1,3]])==3
    assert s.swimInWater([[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]])==16
    print("OK")
