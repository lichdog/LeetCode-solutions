"""
For each value in nums1, the next greater value to its right in nums2, or -1.
Approach: one right-to-left pass over nums2 with a decreasing stack records
every value's next greater element in a map.
Time: O(m + n). Space: O(n).
"""
from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        next_greater = {}
        stack = []
        for x in reversed(nums2):
            while stack and stack[-1] <= x:
                stack.pop()
            next_greater[x] = stack[-1] if stack else -1
            stack.append(x)
        return [next_greater[x] for x in nums1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.nextGreaterElement([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert sol.nextGreaterElement([2, 4], [1, 2, 3, 4]) == [3, -1]
    print("OK")
