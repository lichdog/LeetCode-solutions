"""
Can the deck be split into groups of size X >= 2 with equal values in
each group?
Approach: possible iff the gcd of all value counts is at least 2.
Time: O(n). Space: O(n).
"""
from typing import List
from collections import Counter
import math


class Solution:
    def hasGroupsSizeX(self, deck: List[int]) -> bool:
        g = 0
        for c in Counter(deck).values():
            g = math.gcd(g, c)
        return g >= 2


if __name__ == "__main__":
    s = Solution()
    assert s.hasGroupsSizeX([1,2,3,4,4,3,2,1]) is True
    assert s.hasGroupsSizeX([1,1,1,2,2,2,3,3]) is False
    print("OK")
