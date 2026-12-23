"""
Permute nums1 to maximise the number of positions where it beats nums2.
Approach: sort nums1; assign the smallest card that beats each nums2
value (largest first), otherwise sacrifice the smallest card.
Time: O(n log n). Space: O(n).
"""
from typing import List
from collections import deque


class Solution:
    def advantageCount(self, nums1: List[int],
                       nums2: List[int]) -> List[int]:
        cards = deque(sorted(nums1))
        ans = [0]*len(nums2)
        for i in sorted(range(len(nums2)), key=lambda i: -nums2[i]):
            ans[i] = cards.pop() if cards[-1] > nums2[i] else cards.popleft()
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.advantageCount([2,7,11,15], [1,10,4,11]) == [2,11,7,15]
    assert s.advantageCount([12,24,8,32], [13,25,32,11]) == [24,32,8,12]
    print("OK")
