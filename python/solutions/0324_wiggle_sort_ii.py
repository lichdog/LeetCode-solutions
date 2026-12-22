"""
Reorder in place so nums[0] < nums[1] > nums[2] < nums[3] > ...
Approach: sort, split into a smaller and a larger half, then interleave both halves in reverse so equal values land as far apart as possible.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        ordered = sorted(nums)
        half = (len(nums) + 1) // 2
        nums[0::2] = ordered[:half][::-1]
        nums[1::2] = ordered[half:][::-1]


if __name__ == "__main__":
    sol = Solution()
    for data in ([1, 5, 1, 1, 6, 4], [1, 3, 2, 2, 3, 1]):
        arr = list(data)
        sol.wiggleSort(arr)
        assert sorted(arr) == sorted(data)
        for i in range(len(arr) - 1):
            if i % 2 == 0:
                assert arr[i] < arr[i + 1], arr
            else:
                assert arr[i] > arr[i + 1], arr
    print("OK")
