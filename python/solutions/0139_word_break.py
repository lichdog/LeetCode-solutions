"""
Summary: Decide whether a string can be segmented into dictionary words.
Approach: dp[i] means the first i characters can be segmented; extend from
each reachable position by trying substrings up to the longest word length.
Complexity: O(n * L) time where L is max word length, O(n) space.
"""
from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        max_len = max((len(w) for w in words), default=0)
        dp = [False] * (len(s) + 1)
        dp[0] = True
        for i in range(len(s)):
            if not dp[i]:
                continue
            for j in range(i + 1, min(len(s), i + max_len) + 1):
                if s[i:j] in words:
                    dp[j] = True
        return dp[len(s)]

if __name__ == "__main__":
    sol = Solution()
    assert sol.wordBreak("leetcode", ["leet", "code"]) is True
    assert sol.wordBreak("applepenapple", ["apple", "pen"]) is True
    assert sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    print("OK")
