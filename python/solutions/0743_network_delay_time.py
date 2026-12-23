"""
Time for signal from k to reach all nodes, else -1.
Approach: Dijkstra with heap.
Time: O(E log V). Space: O(V+E).
"""
import heapq
from typing import List
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph=[[] for _ in range(n+1)]
        for a,b,w in times: graph[a].append((b,w))
        dist={k:0}; pq=[(0,k)]
        while pq:
            d,u=heapq.heappop(pq)
            if d>dist.get(u,10**18): continue
            for v,w in graph[u]:
                if d+w<dist.get(v,10**18):
                    dist[v]=d+w; heapq.heappush(pq,(d+w,v))
        return max(dist.values()) if len(dist)==n else -1
if __name__=="__main__":
    s=Solution()
    assert s.networkDelayTime([[2,1,1],[2,3,1],[3,4,1]],4,2)==2
    assert s.networkDelayTime([[1,2,1]],2,1)==1
    assert s.networkDelayTime([[1,2,1]],2,2)==-1
    print("OK")
