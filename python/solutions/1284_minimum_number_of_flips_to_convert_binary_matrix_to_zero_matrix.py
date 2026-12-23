"""
Flipping a cell also flips its 4-directional neighbours; return the
minimum flips to turn the binary matrix into all zeros, or -1.
Approach: encode the matrix as a bitmask (at most 3x3) and BFS over
masks, where each move XORs the flip mask of one cell.
Time: O(2^(m*n) * m * n). Space: O(2^(m*n)).
"""
from collections import deque
from typing import List


class Solution:
    def minFlips(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        start = 0
        for i in range(m):
            for j in range(n):
                if mat[i][j]:
                    start |= 1 << (i * n + j)
        if start == 0:
            return 0
        flips = []
        for i in range(m):
            for j in range(n):
                mask = 0
                for di, dj in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    ni, nj = i + di, j + dj
                    if 0 <= ni < m and 0 <= nj < n:
                        mask |= 1 << (ni * n + nj)
                flips.append(mask)
        seen = {start}
        q = deque([(start, 0)])
        while q:
            state, steps = q.popleft()
            for mask in flips:
                nxt = state ^ mask
                if nxt == 0:
                    return steps + 1
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, steps + 1))
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.minFlips([[0, 0], [0, 1]]) == 3
    assert sol.minFlips([[0]]) == 0
    assert sol.minFlips([[1, 0, 0], [1, 0, 0]]) == -1
    print("OK")
