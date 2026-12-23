"""
Choose a subsequence of the strings whose concatenation has all unique
characters, maximising its length.
Approach: encode each usable string as a 26-bit mask (skipping strings
with repeated letters) and backtrack, taking a string only when its
mask is disjoint from those already chosen.
Time: O(2^n). Space: O(n).
"""
from typing import List


class Solution:
    def maxLength(self, arr: List[str]) -> int:
        masks = []
        for s in arr:
            mask = 0
            for ch in s:
                bit = 1 << (ord(ch) - 97)
                if mask & bit:
                    mask = -1
                    break
                mask |= bit
            if mask >= 0:
                masks.append(mask)
        best = 0

        def dfs(i, used):
            nonlocal best
            best = max(best, bin(used).count("1"))
            for j in range(i, len(masks)):
                if not used & masks[j]:
                    dfs(j + 1, used | masks[j])

        dfs(0, 0)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxLength(["un", "iq", "ue"]) == 4
    assert sol.maxLength(["cha", "r", "act", "ers"]) == 6
    assert sol.maxLength(["abcdefghijklmnopqrstuvwxyz"]) == 26
    print("OK")
