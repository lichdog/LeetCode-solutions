"""
Most frequent word in a paragraph that is not banned.
Approach: extract lowercase words, count unbanned ones, take the max.
Time: O(n). Space: O(n).
"""
from typing import List
from collections import Counter
import re


class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        banned_set = set(banned)
        counts = Counter(w for w in re.findall(r"[a-z]+", paragraph.lower())
                         if w not in banned_set)
        return counts.most_common(1)[0][0]


if __name__ == "__main__":
    s = Solution()
    assert s.mostCommonWord(
        "Bob hit a ball, the hit BALL flew far after it was hit.",
        ["hit"]) == "ball"
    assert s.mostCommonWord("a.", []) == "a"
    print("OK")
