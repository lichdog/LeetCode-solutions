"""
Apply replacements at given indices only where the source substring
actually matches there.
Approach: process replacements right-to-left so earlier indices stay
valid while splicing.
Time: O(n * replacements). Space: O(n).
"""
from typing import List


class Solution:
    def findReplaceString(self, s: str, indices: List[int],
                          sources: List[str], targets: List[str]) -> str:
        for i, src, tgt in sorted(zip(indices, sources, targets),
                                  reverse=True):
            if s.startswith(src, i):
                s = s[:i] + tgt + s[i+len(src):]
        return s


if __name__ == "__main__":
    s = Solution()
    assert s.findReplaceString("abcd", [0,2], ["a","cd"],
                               ["eee","ffff"]) == "eeebffff"
    assert s.findReplaceString("abcd", [0,2], ["ab","ec"],
                               ["eee","ffff"]) == "eeecd"
    print("OK")
