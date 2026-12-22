"""
Tic-tac-toe board reporting the winner after each move, if any.
Approach: keep signed counts per row, column and both diagonals (+1 for player 1, -1 for player 2); a count reaching n in magnitude wins.
Time: O(1) per move. Space: O(n).
"""


class TicTacToe:
    def __init__(self, n: int):
        self.n = n
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.anti = 0

    def move(self, row: int, col: int, player: int) -> int:
        delta = 1 if player == 1 else -1
        self.rows[row] += delta
        self.cols[col] += delta
        if row == col:
            self.diag += delta
        if row + col == self.n - 1:
            self.anti += delta
        if self.n in (abs(self.rows[row]), abs(self.cols[col]),
                      abs(self.diag), abs(self.anti)):
            return player
        return 0


if __name__ == "__main__":
    game = TicTacToe(3)
    assert game.move(0, 0, 1) == 0
    assert game.move(0, 2, 2) == 0
    assert game.move(2, 2, 1) == 0
    assert game.move(1, 1, 2) == 0
    assert game.move(2, 0, 1) == 0
    assert game.move(1, 0, 2) == 0
    assert game.move(2, 1, 1) == 1
    print("OK")
