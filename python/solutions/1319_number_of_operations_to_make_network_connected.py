"""
Minimum cable moves to connect all n computers, or -1 if impossible.
Approach: need at least n-1 cables; answer is the number of connected
components minus one (union-find).
Time: O(n + e alpha). Space: O(n).
"""
from typing import List


class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        if len(connections) < n - 1:
            return -1
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        components = n
        for u, v in connections:
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                components -= 1
        return components - 1


if __name__ == "__main__":
    s = Solution()
    assert s.makeConnected(4, [[0, 1], [0, 2], [1, 2]]) == 1
    assert s.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]) == 2
    assert s.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2]]) == -1
    print("OK")
