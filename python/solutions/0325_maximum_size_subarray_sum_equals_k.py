"""
Longest subarray whose elements sum to exactly k.
Approach: scan prefix sums, remembering the earliest index of each sum; a previous prefix equal to current minus k gives a candidate length.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def maxSubArrayLen(self, nums: List[int], k: int) -> int:
        first_seen = {0: -1}
        prefix = 0
        ans = 0
        for i, x in enumerate(nums):
            prefix += x
            if prefix - k in first_seen:
                ans = max(ans, i - first_seen[prefix - k])
            first_seen.setdefault(prefix, i)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSubArrayLen([1, -1, 5, -2, 3], 3) == 4
    assert sol.maxSubArrayLen([-2, -1, 2, 1], 1) == 2
    print("OK")
