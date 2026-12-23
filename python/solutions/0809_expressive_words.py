"""
A word is stretchy for a query if letter groups of the query of length
at least 3 can be extended to match it, other groups matching exactly.
Approach: compress into (letter, run length) groups and compare.
Time: O(total length). Space: O(length).
"""
from typing import List


class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:
        def groups(t):
            out = []
            for c in t:
                if out and out[-1][0] == c:
                    out[-1][1] += 1
                else:
                    out.append([c, 1])
            return out
        gs = groups(s); ans = 0
        for w in words:
            gw = groups(w)
            if len(gw) == len(gs) and all(
                    a[0] == b[0] and (a[1] == b[1] or
                    (a[1] >= 3 and a[1] > b[1])) for a, b in zip(gs, gw)):
                ans += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.expressiveWords("heeellooo", ["hello","hi","helo"]) == 1
    assert s.expressiveWords("abcd", ["abc"]) == 0
    print("OK")
