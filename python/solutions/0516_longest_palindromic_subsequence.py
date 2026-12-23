"""
Summary: Length of the longest palindromic subsequence of a string.
Approach: DP over intervals by increasing length: matching ends add two to the
inner interval, otherwise drop one end.
Time: O(n^2). Space: O(n^2).
"""


class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j - 1] + 2 if length > 2 else 2
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
        return dp[0][n - 1] if n else 0


if __name__ == "__main__":
    s = Solution()
    assert s.longestPalindromeSubseq("bbbab") == 4
    assert s.longestPalindromeSubseq("cbbd") == 2
    print("OK")
