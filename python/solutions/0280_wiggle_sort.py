"""
Rearrange in place so nums[0] <= nums[1] >= nums[2] <= nums[3] ...
Approach: one pass swapping each adjacent pair that breaks the required up/down pattern for its index.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        for i in range(len(nums) - 1):
            if (i % 2 == 0 and nums[i] > nums[i + 1]) or \
               (i % 2 == 1 and nums[i] < nums[i + 1]):
                nums[i], nums[i + 1] = nums[i + 1], nums[i]


if __name__ == "__main__":
    sol = Solution()
    for nums in ([3, 5, 2, 1, 6, 4], [6, 6, 5, 6, 3, 8]):
        original = sorted(nums)
        sol.wiggleSort(nums)
        assert sorted(nums) == original
        for i in range(len(nums) - 1):
            assert nums[i] <= nums[i + 1] if i % 2 == 0 else nums[i] >= nums[i + 1]
    print("OK")
