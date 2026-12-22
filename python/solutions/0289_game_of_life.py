"""
Advance a binary board one generation under the usual neighbour rules
(live cell survives with 2-3 live neighbours; dead cell is born with
exactly 3), updating in place.
Approach: encode transitions in place (1->0 as 2, 0->1 as 3) so
neighbour counts still see original liveness (values 1 and 2), then decode.
Time: O(m*n). Space: O(1).
"""
from typing import List


class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        m, n = len(board), len(board[0])
        for r in range(m):
            for c in range(n):
                live = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n and board[nr][nc] in (1, 2):
                            live += 1
                if board[r][c] == 1 and live not in (2, 3):
                    board[r][c] = 2
                elif board[r][c] == 0 and live == 3:
                    board[r][c] = 3
        for r in range(m):
            for c in range(n):
                board[r][c] = 1 if board[r][c] in (1, 3) else 0


if __name__ == "__main__":
    sol = Solution()
    b1 = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
    sol.gameOfLife(b1)
    assert b1 == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]
    b2 = [[1, 1], [1, 0]]
    sol.gameOfLife(b2)
    assert b2 == [[1, 1], [1, 1]]
    print("OK")
