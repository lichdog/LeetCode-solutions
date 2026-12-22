"""
Count of index triples whose values sum to less than the target.
Approach: sort, fix the first element, then sweep two pointers;
when a pair fits, every smaller right index fits too.
Time: O(n^2). Space: O(1) extra.
"""
from typing import List


class Solution:
    def threeSumSmaller(self, nums: List[int], target: int) -> int:
        nums.sort()
        count = 0
        for i in range(len(nums) - 2):
            left, right = i + 1, len(nums) - 1
            while left < right:
                if nums[i] + nums[left] + nums[right] < target:
                    count += right - left
                    left += 1
                else:
                    right -= 1
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.threeSumSmaller([-2, 0, 1, 3], 2) == 2
    assert sol.threeSumSmaller([], 0) == 0
    assert sol.threeSumSmaller([0], 0) == 0
    print("OK")
