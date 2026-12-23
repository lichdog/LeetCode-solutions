"""
Find nodes from which every path eventually reaches a terminal node.
Approach: reverse the graph and peel nodes whose out-degree drops to
zero; survivors can reach a cycle.
Time: O(V + E). Space: O(V + E).
"""
from typing import List
from collections import deque


class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        n = len(graph)
        rev = [[] for _ in range(n)]; out = [0]*n
        for u, nbrs in enumerate(graph):
            out[u] = len(nbrs)
            for v in nbrs:
                rev[v].append(u)
        q = deque(i for i in range(n) if out[i] == 0)
        safe = [False]*n
        while q:
            u = q.popleft(); safe[u] = True
            for p in rev[u]:
                out[p] -= 1
                if out[p] == 0:
                    q.append(p)
        return [i for i in range(n) if safe[i]]


if __name__ == "__main__":
    s = Solution()
    assert s.eventualSafeNodes([[1,2],[2,3],[5],[0],[5],[],[]]) == [2,4,5,6]
    assert s.eventualSafeNodes([[1,2,3,4],[1,2],[3,4],[0,4],[]]) == [4]
    print("OK")
