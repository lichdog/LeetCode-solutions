"""
After changing up to three elements arbitrarily, minimise max - min.
Approach: sort; the optimal window drops a total of three from the two ends.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def minDifference(self, nums: List[int]) -> int:
        if len(nums) <= 4:
            return 0
        nums.sort()
        return min(nums[-1 - (3 - i)] - nums[i] for i in range(4))


if __name__ == "__main__":
    s = Solution()
    assert s.minDifference([5, 3, 2, 4]) == 0
    assert s.minDifference([1, 5, 0, 10, 14]) == 1
    assert s.minDifference([3, 100, 20]) == 0
    print("OK")
