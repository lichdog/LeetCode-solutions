"""
Whether the first player can finish with at least as many points as the
second when both alternately take from either end of the array.
Approach: interval DP for the best score difference the player to move can
force on each subarray.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        dp = list(nums)  # dp[j] = best difference on nums[i..j] for current i
        for i in range(len(nums) - 2, -1, -1):
            for j in range(i + 1, len(nums)):
                dp[j] = max(nums[i] - dp[j], nums[j] - dp[j - 1])
        return dp[-1] >= 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.predictTheWinner([1, 5, 2]) is False
    assert sol.predictTheWinner([1, 5, 233, 7]) is True
    print("OK")
