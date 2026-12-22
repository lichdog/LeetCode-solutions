"""
List all ways to place n non-attacking queens on an n x n board.
Approach: row-by-row backtracking with sets for columns and both diagonals.
Time: O(n!). Space: O(n) besides output.
"""
from typing import List


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols, diag1, diag2 = set(), set(), set()
        queens = []
        res = []

        def backtrack(row):
            if row == n:
                res.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return
            for c in range(n):
                if c in cols or row - c in diag1 or row + c in diag2:
                    continue
                cols.add(c)
                diag1.add(row - c)
                diag2.add(row + c)
                queens.append(c)
                backtrack(row + 1)
                queens.pop()
                cols.remove(c)
                diag1.remove(row - c)
                diag2.remove(row + c)

        backtrack(0)
        return res


if __name__ == "__main__":
    sol = Solution()
    norm = lambda xs: sorted(xs)
    assert norm(sol.solveNQueens(4)) == norm([[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]])
    assert sol.solveNQueens(1) == [["Q"]]
    print("OK")
