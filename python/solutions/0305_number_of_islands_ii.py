"""
Land cells are added one by one; report the island count after each addition.
Approach: union-find over grid cells; a new land cell adds an island, then merges with each land neighbour.
Time: O(k alpha(mn)) for k additions. Space: O(mn).
"""
from typing import List


class Solution:
    def numIslands2(self, m: int, n: int, positions: List[List[int]]) -> List[int]:
        parent = [-1] * (m * n)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        islands = 0
        result = []
        for r, c in positions:
            idx = r * n + c
            if parent[idx] != -1:
                result.append(islands)
                continue
            parent[idx] = idx
            islands += 1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and parent[nr * n + nc] != -1:
                    root_a, root_b = find(idx), find(nr * n + nc)
                    if root_a != root_b:
                        parent[root_a] = root_b
                        islands -= 1
            result.append(islands)
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.numIslands2(3, 3, [[0, 0], [0, 1], [1, 2], [2, 1]]) == [1, 1, 2, 3]
    assert sol.numIslands2(1, 1, [[0, 0]]) == [1]
    print("OK")
