"""
Summary: Longest contiguous subarray with equally many 0s and 1s.
Approach: Map 0 to -1 and record first index of each prefix sum; equal prefix
sums bound a balanced subarray.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first = {0: -1}
        balance = ans = 0
        for i, x in enumerate(nums):
            balance += 1 if x else -1
            if balance in first:
                ans = max(ans, i - first[balance])
            else:
                first[balance] = i
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxLength([0, 1]) == 2
    assert s.findMaxLength([0, 1, 0]) == 2
    print("OK")
