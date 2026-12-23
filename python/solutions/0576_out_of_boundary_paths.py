"""
Summary: Count paths of at most maxMove steps from a start cell that leave an
m-by-n grid, modulo 1e9+7.
Approach: DP over moves: dp[cell] = ways to stand there; each step either
moves inside or exits, adding to the answer.
Time: O(maxMove*m*n). Space: O(m*n).
"""


class Solution:
    def findPaths(self, m: int, n: int, maxMove: int,
                  startRow: int, startColumn: int) -> int:
        mod = 10 ** 9 + 7
        dp = [[0] * n for _ in range(m)]
        dp[startRow][startColumn] = 1
        ans = 0
        for _ in range(maxMove):
            nxt = [[0] * n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if not dp[i][j]:
                        continue
                    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        ni, nj = i + di, j + dj
                        if 0 <= ni < m and 0 <= nj < n:
                            nxt[ni][nj] = (nxt[ni][nj] + dp[i][j]) % mod
                        else:
                            ans = (ans + dp[i][j]) % mod
            dp = nxt
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findPaths(2, 2, 2, 0, 0) == 6
    assert s.findPaths(1, 3, 3, 0, 1) == 12
    print("OK")
