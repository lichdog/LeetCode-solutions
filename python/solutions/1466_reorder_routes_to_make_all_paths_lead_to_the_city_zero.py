"""
Minimum road direction flips so every city can reach city 0 (roads form a tree).
Approach: DFS from 0 over the undirected tree; count edges pointing away.
Time: O(n). Space: O(n).
"""
from collections import defaultdict
from typing import List


class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        graph = defaultdict(list)
        for a, b in connections:
            graph[a].append((b, 1))  # travelling a->b means this edge must flip
            graph[b].append((a, 0))
        flips = 0
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for v, cost in graph[u]:
                if v not in seen:
                    seen.add(v)
                    flips += cost
                    stack.append(v)
        return flips


if __name__ == "__main__":
    s = Solution()
    assert s.minReorder(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]) == 3
    assert s.minReorder(5, [[1, 0], [1, 2], [3, 2], [3, 4]]) == 2
    assert s.minReorder(3, [[1, 0], [2, 0]]) == 0
    print("OK")
