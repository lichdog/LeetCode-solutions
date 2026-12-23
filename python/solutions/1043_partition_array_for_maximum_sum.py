"""
Partition into subarrays of length at most k; each element becomes its subarray's maximum. Maximise the total.
Approach: DP over prefixes trying every last-part length up to k.
Time: O(n * k). Space: O(n).
"""
from typing import List


class Solution:
    def maxSumAfterPartitioning(self, arr: List[int], k: int) -> int:
        n = len(arr)
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            best = cur_max = 0
            for length in range(1, min(k, i) + 1):
                cur_max = max(cur_max, arr[i - length])
                best = max(best, dp[i - length] + cur_max * length)
            dp[i] = best
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSumAfterPartitioning([1, 15, 7, 9, 2, 5, 10], 3) == 84
    assert sol.maxSumAfterPartitioning([1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3], 4) == 83
    assert sol.maxSumAfterPartitioning([1], 1) == 1
    print("OK")
