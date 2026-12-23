"""
Characters (with multiplicity) appearing in every word.
Approach: intersect letter counters across words.
Time: O(total letters). Space: O(1) alphabet counters.
"""
from collections import Counter
from typing import List


class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        common = Counter(words[0])
        for w in words[1:]:
            common &= Counter(w)
        return list(common.elements())


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.commonChars(["bella", "label", "roller"])) == ["e", "l", "l"]
    assert sorted(sol.commonChars(["cool", "lock", "cook"])) == ["c", "o"]
    print("OK")
