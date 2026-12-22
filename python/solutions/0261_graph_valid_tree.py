"""
Whether an undirected graph on n labelled nodes forms a valid tree.
Approach: a tree has exactly n - 1 edges and is connected; check
the edge count, then confirm one traversal reaches every node.
Time: O(n + e). Space: O(n + e).
"""
from collections import defaultdict, deque
from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        seen = {0}
        queue = deque([0])
        while queue:
            node = queue.popleft()
            for neighbour in graph[node]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    queue.append(neighbour)
        return len(seen) == n


if __name__ == "__main__":
    sol = Solution()
    assert sol.validTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert sol.validTree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
    print("OK")
