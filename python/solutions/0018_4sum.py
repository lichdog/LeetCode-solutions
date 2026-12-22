"""
Find all unique quadruplets that add up to the target.
Approach: sort, fix two elements with duplicate skipping, then two-pointer scan for the rest.
Time: O(n^3). Space: O(1) besides sorting and output.
"""
from typing import List


class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        n = len(nums)
        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                lo, hi = j + 1, n - 1
                while lo < hi:
                    total = nums[i] + nums[j] + nums[lo] + nums[hi]
                    if total < target:
                        lo += 1
                    elif total > target:
                        hi -= 1
                    else:
                        res.append([nums[i], nums[j], nums[lo], nums[hi]])
                        lo += 1
                        hi -= 1
                        while lo < hi and nums[lo] == nums[lo - 1]:
                            lo += 1
                        while lo < hi and nums[hi] == nums[hi + 1]:
                            hi -= 1
        return res


if __name__ == "__main__":
    sol = Solution()
    norm = lambda xs: sorted(sorted(x) for x in xs)
    assert norm(sol.fourSum([1, 0, -1, 0, -2, 2], 0)) == norm([[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    assert norm(sol.fourSum([2, 2, 2, 2, 2], 8)) == [[2, 2, 2, 2]]
    print("OK")
