"""
Pawns the white rook can capture in one move before a bishop blocks the line.
Approach: scan four directions from the rook until a piece is met.
Time: O(1) on an 8x8 board. Space: O(1).
"""
from typing import List


class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        r = c = 0
        for i in range(8):
            for j in range(8):
                if board[i][j] == 'R':
                    r, c = i, j
        captures = 0
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            while 0 <= nr < 8 and 0 <= nc < 8:
                if board[nr][nc] == 'p':
                    captures += 1
                    break
                if board[nr][nc] == 'B':
                    break
                nr += dr
                nc += dc
        return captures


if __name__ == "__main__":
    sol = Solution()
    assert sol.numRookCaptures([[".",".",".",".",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".","R",".",".",".","p"],[".",".",".",".",".",".",".","."],[".",".",".",".",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".",".",".",".",".","."],[".",".",".",".",".",".",".","."]]) == 3
    assert sol.numRookCaptures([[".",".",".",".",".",".",".","."],[".","p","p","p","p","p",".","."],[".","p","p","B","p","p",".","."],[".","p","B","R","B","p",".","."],[".","p","p","B","p","p",".","."],[".","p","p","p","p","p",".","."],[".",".",".",".",".",".",".","."],[".",".",".",".",".",".",".","."]]) == 0
    assert sol.numRookCaptures([[".",".",".",".",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".","p",".",".",".","."],["p","p",".","R",".","p","B","."],[".",".",".",".",".",".",".","."],[".",".",".","B",".",".",".","."],[".",".",".","p",".",".",".","."],[".",".",".",".",".",".",".","."]]) == 3
    print("OK")
