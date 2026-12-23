"""
Whether undirected graph is two-colourable.
Approach: BFS colouring each component.
Time: O(V+E). Space: O(V).
"""
from collections import deque
from typing import List
class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        color={}
        for s in range(len(graph)):
            if s in color: continue
            color[s]=0; q=deque([s])
            while q:
                u=q.popleft()
                for v in graph[u]:
                    if v not in color: color[v]=color[u]^1; q.append(v)
                    elif color[v]==color[u]: return False
        return True
if __name__=="__main__":
    s=Solution()
    assert s.isBipartite([[1,3],[0,2],[1,3],[0,2]]) is True
    assert s.isBipartite([[1,2,3],[0,2],[0,1,3],[0,2]]) is False
    print("OK")
