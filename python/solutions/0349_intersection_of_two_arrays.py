"""
Distinct values present in both arrays.
Approach: intersect the two sets of values.
Time: O(m + n). Space: O(m + n).
"""
from typing import List


class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return list(set(nums1) & set(nums2))


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.intersection([1, 2, 2, 1], [2, 2])) == [2]
    assert sorted(sol.intersection([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    print("OK")
