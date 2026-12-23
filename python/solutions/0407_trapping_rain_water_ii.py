"""
Water trapped on a height map after rain.
Approach: flood inward from the border with a min-heap of boundary heights;
a cell lower than the lowest boundary traps the difference.
Time: O(mn log mn). Space: O(mn).
"""
import heapq
from typing import List


class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        rows, cols = len(heightMap), len(heightMap[0])
        seen = [[False] * cols for _ in range(rows)]
        heap = []
        for r in range(rows):
            for c in (0, cols - 1):
                heapq.heappush(heap, (heightMap[r][c], r, c))
                seen[r][c] = True
        for c in range(cols):
            for r in (0, rows - 1):
                if not seen[r][c]:
                    heapq.heappush(heap, (heightMap[r][c], r, c))
                    seen[r][c] = True
        water = 0
        while heap:
            height, r, c = heapq.heappop(heap)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not seen[nr][nc]:
                    seen[nr][nc] = True
                    water += max(0, height - heightMap[nr][nc])
                    heapq.heappush(
                        heap, (max(height, heightMap[nr][nc]), nr, nc))
        return water


if __name__ == "__main__":
    sol = Solution()
    assert sol.trapRainWater(
        [[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]) == 4
    assert sol.trapRainWater(
        [[3, 3, 3, 3, 3], [3, 2, 2, 2, 3], [3, 2, 1, 2, 3],
         [3, 2, 2, 2, 3], [3, 3, 3, 3, 3]]) == 10
    print("OK")
