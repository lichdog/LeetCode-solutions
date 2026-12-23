"""
Count battleships on a board where ships are straight, separated, and marked
with X.
Approach: count only each ship's first cell - an X with no X above or left.
Time: O(mn). Space: O(1).
"""
from typing import List


class Solution:
    def countBattleships(self, board: List[List[str]]) -> int:
        ships = 0
        for r, row in enumerate(board):
            for c, cell in enumerate(row):
                if cell != "X":
                    continue
                if r and board[r - 1][c] == "X":
                    continue
                if c and row[c - 1] == "X":
                    continue
                ships += 1
        return ships


if __name__ == "__main__":
    sol = Solution()
    assert sol.countBattleships(
        [["X", ".", ".", "X"], [".", ".", ".", "X"], [".", ".", ".", "X"]]) == 2
    assert sol.countBattleships([["."]]) == 0
    print("OK")
