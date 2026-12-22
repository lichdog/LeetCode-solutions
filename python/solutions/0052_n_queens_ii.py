"""
52. N-Queens II (Hard) - Backtracking
Summary: Count ways to place n non-attacking queens on n x n board.
Approach: Row-by-row backtracking with sets for columns and both
diagonals (r-c and r+c); count completions.
Complexity: O(n!) worst time, O(n) space.
"""

class Solution:
    def totalNQueens(self, n: int) -> int:
        cols, diag1, diag2 = set(), set(), set()
        count = 0
        def bt(row):
            nonlocal count
            if row == n:
                count += 1
                return
            for c in range(n):
                if c in cols or (row - c) in diag1 or (row + c) in diag2:
                    continue
                cols.add(c); diag1.add(row - c); diag2.add(row + c)
                bt(row + 1)
                cols.remove(c); diag1.remove(row - c); diag2.remove(row + c)
        bt(0)
        return count

if __name__ == "__main__":
    s = Solution()
    assert s.totalNQueens(4) == 2
    assert s.totalNQueens(1) == 1
    print("OK")
