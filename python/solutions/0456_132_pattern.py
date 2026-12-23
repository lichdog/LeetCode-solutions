"""
Whether indices i < j < k exist with nums[i] < nums[k] < nums[j].
Approach: scan right to left with a decreasing stack; values popped off it
are candidates for the "2", so remember the largest popped as a threshold
that any later (leftward) smaller value beats.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        stack = []
        best_two = float("-inf")
        for x in reversed(nums):
            if x < best_two:
                return True
            while stack and stack[-1] < x:
                best_two = stack.pop()
            stack.append(x)
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.find132pattern([1, 2, 3, 4]) is False
    assert sol.find132pattern([3, 1, 4, 2]) is True
    assert sol.find132pattern([-1, 3, 2, 0]) is True
    print("OK")
