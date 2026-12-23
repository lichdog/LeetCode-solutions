"""
Maximum sum of a subset of the array that is divisible by three.
Approach: DP over remainders modulo 3 keeping the best achievable sum
for each remainder, updating with each number.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxSumDivThree(self, nums: List[int]) -> int:
        dp = [0, -10 ** 18, -10 ** 18]
        for x in nums:
            dp = [max(dp[r], dp[(r - x) % 3] + x) for r in range(3)]
        return dp[0]


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSumDivThree([3, 6, 5, 1, 8]) == 18
    assert sol.maxSumDivThree([4]) == 0
    assert sol.maxSumDivThree([1, 2, 3, 4, 4]) == 12
    print("OK")
