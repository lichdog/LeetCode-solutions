"""
Cheapest way to cover all travel days with 1-, 7-, and 30-day passes.
Approach: DP over calendar days up to the last travel day.
Time: O(last day). Space: O(last day).
"""
from typing import List


class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        travel = set(days)
        dp = [0] * (days[-1] + 1)
        for d in range(1, days[-1] + 1):
            if d not in travel:
                dp[d] = dp[d - 1]
            else:
                dp[d] = min(dp[max(0, d - 1)] + costs[0],
                            dp[max(0, d - 7)] + costs[1],
                            dp[max(0, d - 30)] + costs[2])
        return dp[-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.mincostTickets([1, 4, 6, 7, 8, 20], [2, 7, 15]) == 11
    assert sol.mincostTickets([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31], [2, 7, 15]) == 17
    print("OK")
