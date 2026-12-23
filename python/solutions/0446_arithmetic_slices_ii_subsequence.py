"""
Number of arithmetic subsequences (not necessarily contiguous) of length at
least three.
Approach: DP where each index keeps, per difference, how many arithmetic
subsequences of length at least two end there; extending a pair adds the
count already ending at the earlier index.
Time: O(n^2). Space: O(n^2) worst case.
"""
from collections import defaultdict
from typing import List


class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [defaultdict(int) for _ in range(n)]
        total = 0
        for i in range(n):
            for j in range(i):
                diff = nums[i] - nums[j]
                extending = dp[j][diff]
                dp[i][diff] += extending + 1
                total += extending
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberOfArithmeticSlices([2, 4, 6, 8, 10]) == 7
    assert sol.numberOfArithmeticSlices([7, 7, 7, 7, 7]) == 16
    print("OK")
