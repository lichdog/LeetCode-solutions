"""
In an undirected connected graph, return the bridges: edges whose
removal increases the number of connected components.
Approach: DFS discovery times and low-link values (Tarjan); a tree edge
parent-child is a bridge when low[child] > disc[parent].
Time: O(n + e). Space: O(n + e).
"""
import sys
from typing import List


class Solution:
    def criticalConnections(self, n: int,
                            connections: List[List[int]]) -> List[List[int]]:
        sys.setrecursionlimit(1000000)
        graph = [[] for _ in range(n)]
        for a, b in connections:
            graph[a].append(b)
            graph[b].append(a)
        disc = [-1] * n
        low = [0] * n
        timer = [0]
        bridges = []

        def dfs(node, parent):
            disc[node] = low[node] = timer[0]
            timer[0] += 1
            for nxt in graph[node]:
                if nxt == parent:
                    continue
                if disc[nxt] == -1:
                    dfs(nxt, node)
                    low[node] = min(low[node], low[nxt])
                    if low[nxt] > disc[node]:
                        bridges.append([node, nxt])
                else:
                    low[node] = min(low[node], disc[nxt])

        dfs(0, -1)
        return bridges


if __name__ == "__main__":
    sol = Solution()
    assert sol.criticalConnections(
        4, [[0, 1], [1, 2], [2, 0], [1, 3]]) == [[1, 3]]
    assert sol.criticalConnections(2, [[0, 1]]) == [[0, 1]]
    print("OK")
