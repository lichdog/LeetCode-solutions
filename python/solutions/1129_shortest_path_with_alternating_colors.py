"""
Directed graph with red and blue edges; for each node give the shortest
path from node 0 whose edge colours alternate, or -1 if unreachable.
Approach: BFS over (node, colour of edge used to arrive) states, since
the next edge must be the other colour; first visit to a node is shortest.
Time: O(n + e). Space: O(n + e).
"""
from collections import deque
from typing import List


class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]],
                                 blueEdges: List[List[int]]) -> List[int]:
        graph = [[[] for _ in range(n)], [[] for _ in range(n)]]
        for a, b in redEdges:
            graph[0][a].append(b)
        for a, b in blueEdges:
            graph[1][a].append(b)
        ans = [-1] * n
        ans[0] = 0
        seen = {(0, 0), (0, 1)}
        q = deque([(0, 0, 0), (0, 1, 0)])
        while q:
            node, colour, dist = q.popleft()
            for nxt in graph[1 - colour][node]:
                if (nxt, 1 - colour) not in seen:
                    seen.add((nxt, 1 - colour))
                    if ans[nxt] == -1:
                        ans[nxt] = dist + 1
                    q.append((nxt, 1 - colour, dist + 1))
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.shortestAlternatingPaths(3, [[0, 1], [1, 2]], []) == [0, 1, -1]
    assert sol.shortestAlternatingPaths(3, [[0, 1]], [[2, 1]]) == [0, 1, -1]
    assert sol.shortestAlternatingPaths(3, [[1, 0]], [[2, 1]]) == [0, -1, -1]
    print("OK")
