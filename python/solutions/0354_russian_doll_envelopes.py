"""
Most envelopes that can nest inside one another, strictly in both dimensions.
Approach: sort width ascending and height descending for equal widths, then
take a longest strictly increasing subsequence of the heights by patience piles.
Time: O(n log n). Space: O(n).
"""
from bisect import bisect_left
from typing import List


class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        envelopes.sort(key=lambda e: (e[0], -e[1]))
        piles = []
        for _, h in envelopes:
            i = bisect_left(piles, h)
            if i == len(piles):
                piles.append(h)
            else:
                piles[i] = h
        return len(piles)


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxEnvelopes([[5, 4], [6, 4], [6, 7], [2, 3]]) == 3
    assert sol.maxEnvelopes([[1, 1], [1, 1], [1, 1]]) == 1
    print("OK")
