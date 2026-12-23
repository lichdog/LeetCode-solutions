"""
For each person, the quietest person among themselves and everyone
richer (directly or indirectly).
Approach: DFS with memoisation over the richer-than graph.
Time: O(V + E). Space: O(V + E).
"""
from typing import List
from functools import lru_cache


class Solution:
    def loudAndRich(self, richer: List[List[int]],
                    quiet: List[int]) -> List[int]:
        n = len(quiet)
        graph = [[] for _ in range(n)]
        for a, b in richer:
            graph[b].append(a)

        @lru_cache(maxsize=None)
        def best(u):
            cand = u
            for v in graph[u]:
                w = best(v)
                if quiet[w] < quiet[cand]:
                    cand = w
            return cand
        return [best(i) for i in range(n)]


if __name__ == "__main__":
    s = Solution()
    assert s.loudAndRich([[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]],
                         [3,2,5,4,6,1,7,0]) == [5,5,2,5,4,5,6,7]
    assert s.loudAndRich([], [0]) == [0]
    print("OK")
