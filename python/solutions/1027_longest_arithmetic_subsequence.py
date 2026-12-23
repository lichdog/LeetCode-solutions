"""
Length of the longest arithmetic subsequence (any common difference).
Approach: DP map per index from difference to best length ending there.
Time: O(n^2). Space: O(n^2).
"""
from typing import List


class Solution:
    def longestArithSeqLength(self, nums: List[int]) -> int:
        best = 2 if len(nums) > 1 else len(nums)
        dp = [dict() for _ in nums]
        for j in range(len(nums)):
            for i in range(j):
                diff = nums[j] - nums[i]
                dp[j][diff] = dp[i].get(diff, 1) + 1
                best = max(best, dp[j][diff])
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestArithSeqLength([3, 6, 9, 12]) == 4
    assert sol.longestArithSeqLength([9, 4, 7, 2, 10]) == 3
    assert sol.longestArithSeqLength([20, 1, 15, 3, 10, 5, 8]) == 4
    print("OK")
