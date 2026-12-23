"""
Each element must increase or decrease by exactly k; smallest possible
max-min spread.
Approach: sort; the optimal split adds k to a prefix and subtracts k
from the rest, so try every split point.
Time: O(n log n). Space: O(1).
"""
from typing import List


class Solution:
    def smallestRangeII(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans = nums[-1] - nums[0]
        for i in range(len(nums)-1):
            hi = max(nums[-1]-k, nums[i]+k)
            lo = min(nums[0]+k, nums[i+1]-k)
            ans = min(ans, hi-lo)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.smallestRangeII([1], 0) == 0
    assert s.smallestRangeII([0,10], 2) == 6
    assert s.smallestRangeII([1,3,6], 3) == 3
    print("OK")
