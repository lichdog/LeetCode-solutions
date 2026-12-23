"""
Maximum non-crossing connecting lines between equal values in two arrays.
Approach: this is longest common subsequence; DP over prefixes.
Time: O(n * m). Space: O(m).
"""
from typing import List


class Solution:
    def maxUncrossedLines(self, nums1: List[int], nums2: List[int]) -> int:
        dp = [0] * (len(nums2) + 1)
        for x in nums1:
            prev = 0
            for j, y in enumerate(nums2, 1):
                cur = dp[j]
                dp[j] = prev + 1 if x == y else max(dp[j], dp[j - 1])
                prev = cur
        return dp[-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxUncrossedLines([1, 4, 2], [1, 2, 4]) == 2
    assert sol.maxUncrossedLines([2, 5, 1, 2, 5], [10, 5, 2, 1, 5, 2]) == 3
    assert sol.maxUncrossedLines([1, 3, 7, 1, 7, 5], [1, 9, 2, 5, 1]) == 2
    print("OK")
