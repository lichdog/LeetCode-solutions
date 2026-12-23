"""
Cheapest src to dst using at most k intermediate stops, else -1.
Approach: Bellman-Ford limited to k+1 rounds using previous-round prices.
Time: O(kE). Space: O(n).
"""
from typing import List
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        INF=float("inf"); dist=[INF]*n; dist[src]=0
        for _ in range(k+1):
            nxt=list(dist)
            for a,b,w in flights:
                if dist[a]+w<nxt[b]: nxt[b]=dist[a]+w
            dist=nxt
        return dist[dst] if dist[dst]!=INF else -1
if __name__=="__main__":
    s=Solution()
    f=[[0,1,100],[1,2,100],[0,2,500]]
    assert s.findCheapestPrice(3,f,0,2,1)==200
    assert s.findCheapestPrice(3,f,0,2,0)==500
    assert s.findCheapestPrice(4,[[0,1,1],[0,2,5],[1,2,1],[2,3,1]],0,3,1)==6
    print("OK")
