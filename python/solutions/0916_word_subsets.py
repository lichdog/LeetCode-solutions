"""
Words that contain every word in words2 as a letter-multiset subset.
Approach: merge words2 requirements into one max-frequency vector and
test each candidate against it.
Time: O(total length). Space: O(1) besides output.
"""
from typing import List
from collections import Counter


class Solution:
    def wordSubsets(self, words1: List[str],
                    words2: List[str]) -> List[str]:
        need = Counter()
        for w in words2:
            for c, k in Counter(w).items():
                need[c] = max(need[c], k)
        return [w for w in words1
                if all(Counter(w)[c] >= k for c, k in need.items())]


if __name__ == "__main__":
    s = Solution()
    base = ["amazon","apple","facebook","google","leetcode"]
    assert s.wordSubsets(base, ["e","o"]) == \
        ["facebook","google","leetcode"]
    assert s.wordSubsets(base, ["l","e"]) == \
        ["apple","google","leetcode"]
    print("OK")
