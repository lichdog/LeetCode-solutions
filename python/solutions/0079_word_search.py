"""
79. Word Search (Medium) - Backtracking
Summary: Can word be traced on board via adjacent cells, no reuse?
Approach: DFS from each matching start cell, marking visited in place
and restoring on backtrack.
Complexity: O(rows*cols*4^L) time, O(L) recursion space.
"""
from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        def dfs(r, c, i):
            if i == len(word):
                return True
            if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
                return False
            board[r][c] = "#"
            found = (dfs(r+1,c,i+1) or dfs(r-1,c,i+1)
                     or dfs(r,c+1,i+1) or dfs(r,c-1,i+1))
            board[r][c] = word[i]
            return found
        return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))

if __name__ == "__main__":
    s = Solution()
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    assert s.exist([r[:] for r in board], "ABCCED") is True
    assert s.exist([r[:] for r in board], "SEE") is True
    assert s.exist([r[:] for r in board], "ABCB") is False
    print("OK")
