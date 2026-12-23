"""
Count sequences of n die rolls where face i never appears more than
rollMax[i] times consecutively, modulo 1e9+7.
Approach: DP over (last face, current run length); rolling a different
face resets the run to 1, rolling the same face extends it if allowed.
Time: O(n * 6 * max rollMax). Space: O(6 * max rollMax).
"""
from typing import List


class Solution:
    def dieSimulator(self, n: int, rollMax: List[int]) -> int:
        mod = 10 ** 9 + 7
        # dp[face][run] for run >= 1
        dp = [[0] * (rollMax[f] + 1) for f in range(6)]
        for f in range(6):
            dp[f][1] = 1
        for _ in range(n - 1):
            totals = [sum(dp[f][1:]) % mod for f in range(6)]
            grand = sum(totals) % mod
            new = [[0] * (rollMax[f] + 1) for f in range(6)]
            for f in range(6):
                new[f][1] = (grand - totals[f]) % mod
                for run in range(2, rollMax[f] + 1):
                    new[f][run] = dp[f][run - 1]
            dp = new
        return sum(sum(dp[f][1:]) for f in range(6)) % mod


if __name__ == "__main__":
    sol = Solution()
    assert sol.dieSimulator(2, [1, 1, 2, 2, 2, 3]) == 34
    assert sol.dieSimulator(2, [1, 1, 1, 1, 1, 1]) == 30
    assert sol.dieSimulator(3, [1, 1, 1, 2, 2, 3]) == 181
    print("OK")
