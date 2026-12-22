"""
Find the one repeated value in an array of n + 1 numbers drawn from 1..n, without modifying it.
Approach: treat values as linked-list pointers; the duplicate is the entrance of the cycle, found with Floyd's tortoise and hare.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow


if __name__ == "__main__":
    sol = Solution()
    assert sol.findDuplicate([1, 3, 4, 2, 2]) == 2
    assert sol.findDuplicate([3, 1, 3, 4, 2]) == 3
    assert sol.findDuplicate([3, 3, 3, 3, 3]) == 3
    print("OK")
