"""
Each element may change by at most k; smallest possible max-min spread.
Approach: the spread can shrink by at most 2k, floored at 0.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def smallestRangeI(self, nums: List[int], k: int) -> int:
        return max(0, max(nums) - min(nums) - 2*k)


if __name__ == "__main__":
    s = Solution()
    assert s.smallestRangeI([1], 0) == 0
    assert s.smallestRangeI([0,10], 2) == 6
    assert s.smallestRangeI([1,3,6], 3) == 0
    print("OK")
