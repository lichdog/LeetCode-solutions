"""
Count islands in a grid of '1' (land) and '0' (water), where land cells
connect horizontally and vertically.

Approach: Scan every cell; each unvisited land cell starts a new island,
and a depth-first flood fill marks its whole connected component as
visited so it is never counted again.
Complexity: O(rows * cols) time, O(rows * cols) worst-case stack/visited.
"""


class Solution:
    def numIslands(self, grid):
        rows, cols = len(grid), len(grid[0])
        seen = [[False] * cols for _ in range(rows)]

        def flood(r, c):
            stack = [(r, c)]
            seen[r][c] = True
            while stack:
                r, c = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols
                            and not seen[nr][nc] and grid[nr][nc] == "1"):
                        seen[nr][nc] = True
                        stack.append((nr, nc))

        islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and not seen[r][c]:
                    islands += 1
                    flood(r, c)
        return islands


if __name__ == "__main__":
    s = Solution()
    grid1 = [["1", "1", "1", "1", "0"],
             ["1", "1", "0", "1", "0"],
             ["1", "1", "0", "0", "0"],
             ["0", "0", "0", "0", "0"]]
    assert s.numIslands(grid1) == 1
    grid2 = [["1", "1", "0", "0", "0"],
             ["1", "1", "0", "0", "0"],
             ["0", "0", "1", "0", "0"],
             ["0", "0", "0", "1", "1"]]
    assert s.numIslands(grid2) == 3
    print("OK")
