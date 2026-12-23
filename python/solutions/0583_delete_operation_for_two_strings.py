"""
Summary: Minimum deletions from either of two strings to make them equal.
Approach: Keep a longest common subsequence; delete everything else, so the
answer is len1 + len2 - 2*LCS, computed with DP.
Time: O(m*n). Space: O(n).
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [0] * (len(word2) + 1)
        for ch1 in word1:
            prev = 0
            for j, ch2 in enumerate(word2, 1):
                old = dp[j]
                dp[j] = prev + 1 if ch1 == ch2 else max(dp[j], dp[j - 1])
                prev = old
        return len(word1) + len(word2) - 2 * dp[-1]


if __name__ == "__main__":
    s = Solution()
    assert s.minDistance("sea", "eat") == 2
    assert s.minDistance("leetcode", "etco") == 4
    print("OK")
