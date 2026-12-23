"""
Split people into two groups so no disliking pair shares a group.
Approach: build the dislike graph and 2-colour each component (BFS).
Time: O(V + E). Space: O(V + E).
"""
from typing import List
from collections import deque


class Solution:
    def possibleBipartition(self, n: int,
                            dislikes: List[List[int]]) -> bool:
        graph = [[] for _ in range(n+1)]
        for a, b in dislikes:
            graph[a].append(b); graph[b].append(a)
        colour = [0]*(n+1)
        for start in range(1, n+1):
            if colour[start]:
                continue
            colour[start] = 1; q = deque([start])
            while q:
                u = q.popleft()
                for v in graph[u]:
                    if colour[v] == colour[u]:
                        return False
                    if not colour[v]:
                        colour[v] = -colour[u]; q.append(v)
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.possibleBipartition(4, [[1,2],[1,3],[2,4]]) is True
    assert s.possibleBipartition(3, [[1,2],[1,3],[2,3]]) is False
    assert s.possibleBipartition(
        5, [[1,2],[2,3],[3,4],[4,5],[1,5]]) is False
    print("OK")
