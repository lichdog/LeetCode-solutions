"""
Fewest perfect squares that sum to n.
Approach: DP where dp[x] is the best count for x, extending by one square at a time.
Time: O(n sqrt n). Space: O(n).
"""


class Solution:
    def numSquares(self, n: int) -> int:
        squares = [i * i for i in range(1, int(n ** 0.5) + 1)]
        dp = [0] + [n + 1] * n
        for x in range(1, n + 1):
            for sq in squares:
                if sq > x:
                    break
                dp[x] = min(dp[x], dp[x - sq] + 1)
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numSquares(12) == 3
    assert sol.numSquares(13) == 2
    print("OK")
