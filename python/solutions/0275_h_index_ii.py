"""
H-index of a citation list that is already sorted ascending.
Approach: binary search for the first position where citations[i] >= n - i; the answer is n minus that position.
Time: O(log n). Space: O(1).
"""
from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if citations[mid] >= n - mid:
                hi = mid
            else:
                lo = mid + 1
        return n - lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.hIndex([0, 1, 3, 5, 6]) == 3
    assert sol.hIndex([1, 2, 100]) == 2
    print("OK")
