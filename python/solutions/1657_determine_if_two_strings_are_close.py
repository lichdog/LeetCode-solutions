"""
Decide whether one string can become another by swapping characters
anywhere and by swapping the identities of two letters throughout.
Approach: those operations preserve the set of letters present and the
multiset of letter frequencies, and those two conditions are also
sufficient, so compare both.
Time: O(n). Space: O(a) for alphabet size a.
"""
from collections import Counter


class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        c1, c2 = Counter(word1), Counter(word2)
        return c1.keys() == c2.keys() and sorted(c1.values()) == sorted(c2.values())


if __name__ == "__main__":
    sol = Solution()
    assert sol.closeStrings("abc", "bca") is True
    assert sol.closeStrings("a", "aa") is False
    assert sol.closeStrings("cabbba", "abbccc") is True
    assert sol.closeStrings("cabbba", "aabbss") is False
    print("OK")
