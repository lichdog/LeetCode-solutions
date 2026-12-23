"""
Summary: For each element of a circular array, find the next strictly greater
element going around the circle, or -1 if there is none.
Approach: Scan twice the length with a decreasing monotonic stack of indices;
an element resolves every stacked index smaller than it.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [-1] * n
        stack = []
        for i in range(2 * n):
            while stack and nums[stack[-1]] < nums[i % n]:
                ans[stack.pop()] = nums[i % n]
            if i < n:
                stack.append(i)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.nextGreaterElements([1, 2, 1]) == [2, -1, 2]
    assert s.nextGreaterElements([1, 2, 3, 4, 3]) == [2, 3, 4, -1, 4]
    print("OK")
