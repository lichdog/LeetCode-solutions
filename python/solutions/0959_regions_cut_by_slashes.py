"""
Number of regions formed by slashes inside grid cells.
Approach: split each cell into four triangles and union-find triangles not separated by a slash, plus across cell borders.
Time: O(n^2 alpha). Space: O(n^2).
"""
from typing import List


class Solution:
    def regionsBySlashes(self, grid: List[str]) -> int:
        n = len(grid)
        parent = list(range(4 * n * n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        # triangles: 0 top, 1 right, 2 bottom, 3 left
        for r in range(n):
            for c in range(n):
                base = 4 * (r * n + c)
                ch = grid[r][c]
                if ch != '/':
                    union(base, base + 1)
                    union(base + 2, base + 3)
                if ch != '\\':
                    union(base, base + 3)
                    union(base + 1, base + 2)
                if r + 1 < n:
                    union(base + 2, base + 4 * n)
                if c + 1 < n:
                    union(base + 1, base + 4 + 3)
        return len({find(i) for i in range(4 * n * n)})


if __name__ == "__main__":
    sol = Solution()
    assert sol.regionsBySlashes([" /", "/ "]) == 2
    assert sol.regionsBySlashes([" /", "  "]) == 1
    assert sol.regionsBySlashes(["/\\", "\\/"]) == 5
    print("OK")
