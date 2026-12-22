"""
Largest length product of two words sharing no letter.
Approach: encode each word as a 26-bit letter mask, keep the longest word per mask, then compare mask pairs for disjointness.
Time: O(n^2 + total length). Space: O(n).
"""
from typing import List


class Solution:
    def maxProduct(self, words: List[str]) -> int:
        best = {}
        for w in words:
            mask = 0
            for ch in w:
                mask |= 1 << (ord(ch) - 97)
            if len(w) > best.get(mask, 0):
                best[mask] = len(w)
        items = list(best.items())
        ans = 0
        for i, (m1, l1) in enumerate(items):
            for m2, l2 in items[i + 1:]:
                if not m1 & m2:
                    ans = max(ans, l1 * l2)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxProduct(["abcw", "baz", "foo", "bar", "xtfn", "abcdef"]) == 16
    assert sol.maxProduct(["a", "ab", "abc", "d", "cd", "bcd", "abcd"]) == 4
    assert sol.maxProduct(["a", "aa", "aaa", "aaaa"]) == 0
    print("OK")
