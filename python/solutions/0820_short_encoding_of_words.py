"""
Shortest reference string encoding all words as #-separated suffixes.
Approach: drop words that are suffixes of other words; sum len+1 for
the rest.
Time: O(total length^2) worst case. Space: O(total length).
"""
from typing import List


class Solution:
    def minimumLengthEncoding(self, words: List[str]) -> int:
        keep = set(words)
        for w in words:
            for i in range(1, len(w)):
                keep.discard(w[i:])
        return sum(len(w) + 1 for w in keep)


if __name__ == "__main__":
    s = Solution()
    assert s.minimumLengthEncoding(["time","me","bell"]) == 10
    assert s.minimumLengthEncoding(["t"]) == 2
    print("OK")
