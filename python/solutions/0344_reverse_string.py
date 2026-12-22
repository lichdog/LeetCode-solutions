"""
Reverse a list of characters in place.
Approach: swap symmetric positions with two pointers moving inward.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        lo, hi = 0, len(s) - 1
        while lo < hi:
            s[lo], s[hi] = s[hi], s[lo]
            lo += 1
            hi -= 1


if __name__ == "__main__":
    sol = Solution()
    a = ["h", "e", "l", "l", "o"]
    sol.reverseString(a)
    assert a == ["o", "l", "l", "e", "h"]
    b = ["H", "a", "n", "n", "a", "h"]
    sol.reverseString(b)
    assert b == ["h", "a", "n", "n", "a", "H"]
    print("OK")
