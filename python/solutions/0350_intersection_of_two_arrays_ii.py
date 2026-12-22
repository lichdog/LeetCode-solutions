"""
Values common to both arrays, keeping the smaller multiplicity of each.
Approach: count one array, then walk the other, emitting and decrementing on each match.
Time: O(m + n). Space: O(min(m, n)).
"""
from collections import Counter
from typing import List


class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        counts = Counter(nums1)
        ans = []
        for x in nums2:
            if counts[x] > 0:
                ans.append(x)
                counts[x] -= 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.intersect([1, 2, 2, 1], [2, 2])) == [2, 2]
    assert sorted(sol.intersect([4, 9, 5], [9, 4, 9, 8, 4])) == [4, 9]
    print("OK")
