"""
Summary: Maximum average of any contiguous subarray of length k.
Approach: Sliding window sum; track the largest window total and divide by k.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window = sum(nums[:k])
        best = window
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k


if __name__ == "__main__":
    s = Solution()
    assert s.findMaxAverage([1, 12, -5, -6, 50, 3], 4) == 12.75
    assert s.findMaxAverage([5], 1) == 5.0
    print("OK")
