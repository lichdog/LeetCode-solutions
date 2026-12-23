"""
Sort an array of integers.
Approach: merge sort, splitting and merging sorted halves.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) <= 1:
            return nums
        mid = len(nums)//2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])
        out = []; i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        return out + left[i:] + right[j:]


if __name__ == "__main__":
    s = Solution()
    assert s.sortArray([5,2,3,1]) == [1,2,3,5]
    assert s.sortArray([5,1,1,2,0,0]) == [0,0,1,1,2,5]
    print("OK")
