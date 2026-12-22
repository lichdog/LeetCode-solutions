"""
4. Median of Two Sorted Arrays (Hard) - Binary Search
Summary: Median of two sorted arrays in logarithmic time.
Approach: Binary search a cut in the shorter array; the matching cut
in the other array must have all left elements <= all right elements.
Median comes from the border elements.
Complexity: O(log(min(m,n))) time, O(1) space.
"""
from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2       # elements taken from nums1
            j = half - i             # elements taken from nums2
            left1 = nums1[i-1] if i > 0 else float("-inf")
            right1 = nums1[i] if i < m else float("inf")
            left2 = nums2[j-1] if j > 0 else float("-inf")
            right2 = nums2[j] if j < n else float("inf")
            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2:
                    return float(max(left1, left2))
                return (max(left1, left2) + min(right1, right2)) / 2
            if left1 > right2:
                hi = i - 1
            else:
                lo = i + 1
        raise ValueError("inputs must be sorted")

if __name__ == "__main__":
    s = Solution()
    assert s.findMedianSortedArrays([1,3], [2]) == 2.0
    assert s.findMedianSortedArrays([1,2], [3,4]) == 2.5
    print("OK")
