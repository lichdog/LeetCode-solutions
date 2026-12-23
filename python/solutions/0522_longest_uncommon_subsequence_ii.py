"""
Summary: Among a list of strings, longest string that is not a subsequence of
any other string in the list, or -1.
Approach: Try strings longest-first; a candidate fails if it is a subsequence
of a different string, otherwise it is the answer.
Time: O(k^2 * L). Space: O(1) extra.
"""
from typing import List


class Solution:
    def findLUSlength(self, strs: List[str]) -> int:
        def is_subseq(a, b):
            it = iter(b)
            return all(ch in it for ch in a)

        for cand in sorted(strs, key=len, reverse=True):
            if sum(1 for other in strs if is_subseq(cand, other)) == 1:
                return len(cand)
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.findLUSlength(["aba", "cdc", "eae"]) == 3
    assert s.findLUSlength(["aaa", "aaa", "aa"]) == -1
    print("OK")
