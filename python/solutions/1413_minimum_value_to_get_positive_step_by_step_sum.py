"""
Smallest positive start value so the running sum never drops below 1.
Approach: track the minimum prefix sum; start = 1 - min(0, that minimum).
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minStartValue(self, nums: List[int]) -> int:
        running = lowest = 0
        for x in nums:
            running += x
            lowest = min(lowest, running)
        return 1 - lowest


if __name__ == "__main__":
    s = Solution()
    assert s.minStartValue([-3, 2, -3, 4, 2]) == 5
    assert s.minStartValue([1, 2]) == 1
    assert s.minStartValue([1, -2, -3]) == 5
    print("OK")
