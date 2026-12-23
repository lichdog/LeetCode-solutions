"""
The k-th positive integer missing from a strictly increasing array.
Approach: binary search how many numbers are missing before each index.
Time: O(log n). Space: O(1).
"""
from typing import List


class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] - (mid + 1) < k:
                lo = mid + 1
            else:
                hi = mid
        return lo + k


if __name__ == "__main__":
    s = Solution()
    assert s.findKthPositive([2, 3, 4, 7, 11], 5) == 9
    assert s.findKthPositive([1, 2, 3, 4], 2) == 6
    print("OK")
