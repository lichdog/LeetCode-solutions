"""
Summary: Reveal a Minesweeper cell: a mine becomes X, a cell next to mines
shows their count, and empty regions flood open.
Approach: DFS from the clicked cell; stop expanding at numbered cells.
Time: O(m*n). Space: O(m*n) recursion worst case.
"""
from typing import List


class Solution:
    def updateBoard(self, board: List[List[str]], click: List[int]) -> List[List[str]]:
        m, n = len(board), len(board[0])
        x, y = click
        if board[x][y] == "M":
            board[x][y] = "X"
            return board

        def reveal(i, j):
            if not (0 <= i < m and 0 <= j < n) or board[i][j] != "E":
                return
            mines = sum(
                1 for di in (-1, 0, 1) for dj in (-1, 0, 1)
                if 0 <= i + di < m and 0 <= j + dj < n
                and board[i + di][j + dj] == "M")
            if mines:
                board[i][j] = str(mines)
            else:
                board[i][j] = "B"
                for di in (-1, 0, 1):
                    for dj in (-1, 0, 1):
                        reveal(i + di, j + dj)

        reveal(x, y)
        return board


if __name__ == "__main__":
    s = Solution()
    board = [["E", "E", "E", "E", "E"], ["E", "E", "M", "E", "E"],
             ["E", "E", "E", "E", "E"], ["E", "E", "E", "E", "E"]]
    assert s.updateBoard([row[:] for row in board], [3, 0]) == [
        ["B", "1", "E", "1", "B"], ["B", "1", "M", "1", "B"],
        ["B", "1", "1", "1", "B"], ["B", "B", "B", "B", "B"]]
    board2 = [["B", "1", "E", "1", "B"], ["B", "1", "M", "1", "B"],
              ["B", "1", "1", "1", "B"], ["B", "B", "B", "B", "B"]]
    assert s.updateBoard(board2, [1, 2])[1][2] == "X"
    print("OK")
