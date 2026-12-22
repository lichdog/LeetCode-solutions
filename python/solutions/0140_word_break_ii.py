"""
Every way to segment a string into dictionary words, space-joined.
Approach: memoised recursion on the suffix start index; try each
dictionary word that matches there and prepend it to every
segmentation of the rest.
Time: O(n^2 + output size). Space: O(n + output size).
"""
from functools import lru_cache
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        words = set(wordDict)
        max_len = max((len(w) for w in words), default=0)

        @lru_cache(maxsize=None)
        def solve(start):
            if start == len(s):
                return [""]
            out = []
            for end in range(start + 1, min(len(s), start + max_len) + 1):
                word = s[start:end]
                if word in words:
                    for rest in solve(end):
                        out.append(word + (" " + rest if rest else ""))
            return out

        return solve(0)


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"])) == sorted(
        ["cats and dog", "cat sand dog"]
    )
    assert sorted(sol.wordBreak("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"])) == sorted(
        ["pine apple pen apple", "pineapple pen apple", "pine applepen apple"]
    )
    assert sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) == []
    print("OK")
