"""
Given the moves of a tic-tac-toe game (A first, alternating), return
"A", "B", "Draw", or "Pending" if the game is unfinished.
Approach: replay moves onto a board, checking the eight winning lines
after each move; a full board with no winner is a draw.
Time: O(moves). Space: O(1).
"""
from typing import List


class Solution:
    def tictactoe(self, moves: List[List[int]]) -> str:
        board = [[""] * 3 for _ in range(3)]
        lines = ([[(r, c) for c in range(3)] for r in range(3)]
                 + [[(r, c) for r in range(3)] for c in range(3)]
                 + [[(i, i) for i in range(3)],
                    [(i, 2 - i) for i in range(3)]])
        for turn, (r, c) in enumerate(moves):
            player = "A" if turn % 2 == 0 else "B"
            board[r][c] = player
            if any(all(board[x][y] == player for x, y in line)
                   for line in lines):
                return player
        return "Draw" if len(moves) == 9 else "Pending"


if __name__ == "__main__":
    sol = Solution()
    assert sol.tictactoe([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]) == "A"
    assert sol.tictactoe(
        [[0, 0], [1, 1], [0, 1], [0, 2], [1, 0], [2, 0]]) == "B"
    assert sol.tictactoe(
        [[0, 0], [1, 1], [2, 0], [1, 0], [1, 2],
         [2, 1], [0, 1], [0, 2], [2, 2]]) == "Draw"
    assert sol.tictactoe([[0, 0], [1, 1]]) == "Pending"
    print("OK")
