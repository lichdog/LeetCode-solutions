"""
Words appearing exactly once across both sentences.
Approach: count all words from both and keep singletons.
Time: O(n). Space: O(n).
"""
from typing import List
from collections import Counter


class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        counts = Counter(s1.split()) + Counter(s2.split())
        return [w for w, c in counts.items() if c == 1]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.uncommonFromSentences(
        "this apple is sweet", "this apple is sour")) == ["sour", "sweet"]
    assert s.uncommonFromSentences("apple apple", "banana") == ["banana"]
    print("OK")
