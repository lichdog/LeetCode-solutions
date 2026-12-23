"""
Highest success probability of any path from start to end in an undirected
weighted graph (edge weights are probabilities).
Approach: Dijkstra variant maximising the product, with a max-heap.
Time: O(e log n). Space: O(n + e).
"""
import heapq
from collections import defaultdict
from typing import List


class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float],
                       start_node: int, end_node: int) -> float:
        graph = defaultdict(list)
        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))
        best = [0.0] * n
        best[start_node] = 1.0
        heap = [(-1.0, start_node)]
        while heap:
            neg_p, u = heapq.heappop(heap)
            p = -neg_p
            if u == end_node:
                return p
            if p < best[u]:
                continue
            for v, w in graph[u]:
                if p * w > best[v]:
                    best[v] = p * w
                    heapq.heappush(heap, (-best[v], v))
        return best[end_node]


if __name__ == "__main__":
    s = Solution()
    assert abs(s.maxProbability(3, [[0, 1], [1, 2], [0, 2]], [0.5, 0.5, 0.2], 0, 2) - 0.25) < 1e-9
    assert abs(s.maxProbability(3, [[0, 1], [1, 2], [0, 2]], [0.5, 0.5, 0.3], 0, 2) - 0.3) < 1e-9
    assert s.maxProbability(3, [[0, 1]], [0.5], 0, 2) == 0.0
    print("OK")
