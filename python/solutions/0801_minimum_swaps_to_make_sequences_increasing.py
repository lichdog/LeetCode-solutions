"""
Swap elements between two arrays at chosen positions so both become
strictly increasing, using as few swaps as possible.
Approach: DP with two states (previous pair kept or swapped), moving only
when ordering constraints allow.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minSwap(self, nums1: List[int], nums2: List[int]) -> int:
        keep, swap = 0, 1
        for i in range(1, len(nums1)):
            nk = ns = float("inf")
            if nums1[i] > nums1[i-1] and nums2[i] > nums2[i-1]:
                nk = min(nk, keep); ns = min(ns, swap + 1)
            if nums1[i] > nums2[i-1] and nums2[i] > nums1[i-1]:
                nk = min(nk, swap); ns = min(ns, keep + 1)
            keep, swap = nk, ns
        return min(keep, swap)


if __name__ == "__main__":
    s = Solution()
    assert s.minSwap([1,3,5,4], [1,2,3,7]) == 1
    assert s.minSwap([0,3,5,8,9], [2,1,4,6,9]) == 1
    print("OK")
