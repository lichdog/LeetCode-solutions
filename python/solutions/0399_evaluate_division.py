"""
399. Evaluate Division (Medium) - Graph General
Summary: Given equations a/b=value, answer ratio queries or -1.
Approach: Build weighted directed graph (edge a->b weight v, b->a 1/v),
DFS per query multiplying weights along the path.
Complexity: O(Q*(V+E)) time, O(V+E) space.
"""
from typing import List
from collections import defaultdict

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float],
                     queries: List[List[str]]) -> List[float]:
        graph = defaultdict(dict)
        for (a, b), v in zip(equations, values):
            graph[a][b] = v
            graph[b][a] = 1.0 / v
        def dfs(cur, target, seen, prod):
            if cur == target:
                return prod
            seen.add(cur)
            for nb, w in graph[cur].items():
                if nb not in seen:
                    r = dfs(nb, target, seen, prod * w)
                    if r != -1.0:
                        return r
            return -1.0
        out = []
        for a, b in queries:
            if a not in graph or b not in graph:
                out.append(-1.0)
            else:
                out.append(dfs(a, b, set(), 1.0))
        return out

if __name__ == "__main__":
    s = Solution()
    r = s.calcEquation([["a","b"],["b","c"]], [2.0,3.0],
                       [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]])
    assert r == [6.0, 0.5, -1.0, 1.0, -1.0], r
    r = s.calcEquation([["a","b"],["b","c"],["bc","cd"]], [1.5,2.5,5.0],
                       [["a","c"],["c","b"],["bc","cd"],["cd","bc"]])
    assert r == [3.75, 0.4, 5.0, 0.2], r
    r = s.calcEquation([["a","b"]], [0.5],
                       [["a","b"],["b","a"],["a","c"],["x","y"]])
    assert r == [0.5, 2.0, -1.0, -1.0], r
    print("OK")
