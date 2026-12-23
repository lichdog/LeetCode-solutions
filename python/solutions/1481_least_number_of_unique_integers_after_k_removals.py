"""
Remove exactly k elements to minimise the number of distinct values left.
Approach: wipe out the rarest values first.
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        freqs = sorted(Counter(arr).values())
        remaining = len(freqs)
        for f in freqs:
            if k >= f:
                k -= f
                remaining -= 1
            else:
                break
        return remaining


if __name__ == "__main__":
    s = Solution()
    assert s.findLeastNumOfUniqueInts([5, 5, 4], 1) == 1
    assert s.findLeastNumOfUniqueInts([4, 3, 1, 1, 3, 3, 2], 3) == 2
    print("OK")
