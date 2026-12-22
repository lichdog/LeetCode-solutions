"""
Find the sum of three elements closest to the target.
Approach: sort, fix one element, then two-pointer scan tracking the best sum seen.
Time: O(n^2). Space: O(1) besides sorting.
"""
from typing import List


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        best = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            lo, hi = i + 1, len(nums) - 1
            while lo < hi:
                total = nums[i] + nums[lo] + nums[hi]
                if abs(total - target) < abs(best - target):
                    best = total
                if total < target:
                    lo += 1
                elif total > target:
                    hi -= 1
                else:
                    return total
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.threeSumClosest([-1, 2, 1, -4], 1) == 2
    assert sol.threeSumClosest([0, 0, 0], 1) == 0
    print("OK")
