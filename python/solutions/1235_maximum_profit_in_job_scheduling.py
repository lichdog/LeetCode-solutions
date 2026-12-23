"""
Jobs have start, end and profit; choose non-overlapping jobs (one may
start when another ends) maximising total profit.
Approach: sort by end time; DP over jobs where taking a job jumps back
via binary search to the last job ending by its start.
Time: O(n log n). Space: O(n).
"""
from bisect import bisect_right
from typing import List


class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int],
                      profit: List[int]) -> int:
        jobs = sorted(zip(endTime, startTime, profit))
        ends = [job[0] for job in jobs]
        dp = [0] * (len(jobs) + 1)
        for i, (end, start, gain) in enumerate(jobs, 1):
            prev = bisect_right(ends, start, 0, i - 1)
            dp[i] = max(dp[i - 1], dp[prev] + gain)
        return dp[-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.jobScheduling([1, 2, 3, 3], [3, 4, 5, 6],
                             [50, 10, 40, 70]) == 120
    assert sol.jobScheduling([1, 2, 3, 4, 6], [3, 5, 10, 6, 9],
                             [20, 20, 100, 70, 60]) == 150
    assert sol.jobScheduling([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6
    print("OK")
