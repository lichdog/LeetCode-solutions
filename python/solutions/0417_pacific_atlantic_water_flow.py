"""
Cells whose rain water can reach both the Pacific (top/left) and Atlantic
(bottom/right) oceans, flowing only to equal or lower heights.
Approach: flood-fill uphill from each ocean's border and intersect the two
reachable sets.
Time: O(mn). Space: O(mn).
"""
from collections import deque
from typing import List


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        def reach(starts):
            seen = set(starts)
            queue = deque(starts)
            while queue:
                r, c = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols
                            and (nr, nc) not in seen
                            and heights[nr][nc] >= heights[r][c]):
                        seen.add((nr, nc))
                        queue.append((nr, nc))
            return seen

        pacific = reach([(0, c) for c in range(cols)]
                        + [(r, 0) for r in range(rows)])
        atlantic = reach([(rows - 1, c) for c in range(cols)]
                         + [(r, cols - 1) for r in range(rows)])
        return [list(cell) for cell in sorted(pacific & atlantic)]


if __name__ == "__main__":
    sol = Solution()
    assert sol.pacificAtlantic(
        [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1],
         [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]) == [
        [0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    assert sol.pacificAtlantic([[1]]) == [[0, 0]]
    print("OK")
