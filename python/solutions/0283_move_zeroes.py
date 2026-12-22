"""
Move all zeroes to the end in place, keeping the order of the rest.
Approach: a write pointer compacts non-zero values to the front, then the tail is filled with zeroes.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write = 0
        for x in nums:
            if x != 0:
                nums[write] = x
                write += 1
        for i in range(write, len(nums)):
            nums[i] = 0


if __name__ == "__main__":
    sol = Solution()
    nums = [0, 1, 0, 3, 12]
    sol.moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]
    nums = [0]
    sol.moveZeroes(nums)
    assert nums == [0]
    print("OK")
