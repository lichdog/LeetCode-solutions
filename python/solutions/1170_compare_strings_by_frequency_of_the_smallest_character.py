"""
For a string, f(s) is how often its smallest character occurs. For each
query, count words with f(word) greater than f(query).
Approach: compute f for all words, sort, and binary-search each query.
Time: O((q + w) * len + w log w). Space: O(w).
"""
from bisect import bisect_right
from typing import List


class Solution:
    def numSmallerByFrequency(self, queries: List[str],
                               words: List[str]) -> List[int]:
        def f(s):
            return s.count(min(s))

        word_fs = sorted(f(w) for w in words)
        return [len(words) - bisect_right(word_fs, f(q)) for q in queries]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numSmallerByFrequency(["cbd"], ["zaaaz"]) == [1]
    assert sol.numSmallerByFrequency(
        ["bbb", "cc"], ["a", "aa", "aaa", "aaaa"]) == [1, 2]
    print("OK")
