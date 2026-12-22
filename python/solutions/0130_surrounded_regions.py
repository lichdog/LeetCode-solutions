"""
Flip every 'O' region that is completely surrounded by 'X' to 'X', in
place. 'O' cells connected to the border are never flipped.

Approach: Flood fill inward from every border 'O', marking those cells
with a temporary symbol; afterwards, remaining 'O' cells are surrounded
and become 'X', and marked cells are restored to 'O'.
Complexity: O(rows * cols) time, O(rows * cols) worst-case stack space.
"""


class Solution:
    def solve(self, board):
        if not board or not board[0]:
            return
        rows, cols = len(board), len(board[0])

        def mark(r, c):
            stack = [(r, c)]
            board[r][c] = "#"
            while stack:
                r, c = stack.pop()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                    if (0 <= nr < rows and 0 <= nc < cols
                            and board[nr][nc] == "O"):
                        board[nr][nc] = "#"
                        stack.append((nr, nc))

        for r in range(rows):
            for c in (0, cols - 1):
                if board[r][c] == "O":
                    mark(r, c)
        for c in range(cols):
            for r in (0, rows - 1):
                if board[r][c] == "O":
                    mark(r, c)
        for r in range(rows):
            for c in range(cols):
                board[r][c] = "O" if board[r][c] == "#" else "X"


if __name__ == "__main__":
    s = Solution()
    board = [["X", "X", "X", "X"],
             ["X", "O", "O", "X"],
             ["X", "X", "O", "X"],
             ["X", "O", "X", "X"]]
    s.solve(board)
    assert board == [["X", "X", "X", "X"],
                     ["X", "X", "X", "X"],
                     ["X", "X", "X", "X"],
                     ["X", "O", "X", "X"]]
    single = [["X"]]
    s.solve(single)
    assert single == [["X"]]
    print("OK")
