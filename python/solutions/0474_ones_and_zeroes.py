"""
Largest subset of binary strings using at most m zeros and n ones in total.
Approach: two-dimensional knapsack DP over (zeros, ones) budgets, updating
backwards so each string is used once.
Time: O(len(strs) * m * n). Space: O(m * n).
"""
from typing import List


class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for s in strs:
            zeros = s.count("0")
            ones = len(s) - zeros
            for z in range(m, zeros - 1, -1):
                for o in range(n, ones - 1, -1):
                    dp[z][o] = max(dp[z][o], dp[z - zeros][o - ones] + 1)
        return dp[m][n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMaxForm(["10", "0001", "111001", "1", "0"], 5, 3) == 4
    assert sol.findMaxForm(["10", "0", "1"], 1, 1) == 2
    print("OK")
