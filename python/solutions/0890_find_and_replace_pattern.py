"""
Words that match a pattern under a bijective letter renaming.
Approach: check a consistent two-way mapping between word and pattern
characters.
Time: O(words * length). Space: O(length).
"""
from typing import List


class Solution:
    def findAndReplacePattern(self, words: List[str],
                              pattern: str) -> List[str]:
        def matches(w):
            if len(w) != len(pattern):
                return False
            fwd, bwd = {}, {}
            for a, b in zip(w, pattern):
                if fwd.setdefault(a, b) != b or bwd.setdefault(b, a) != a:
                    return False
            return True
        return [w for w in words if matches(w)]


if __name__ == "__main__":
    s = Solution()
    assert s.findAndReplacePattern(
        ["abc","deq","mee","aqq","dkd","ccc"], "abb") == ["mee","aqq"]
    assert s.findAndReplacePattern(["a","b","c"], "a") == ["a","b","c"]
    print("OK")
