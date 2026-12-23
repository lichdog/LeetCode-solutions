"""
Partition the string into exactly k substrings, changing characters as
needed so each part is a palindrome; return the minimum changes.
Approach: precompute the change cost of every substring (mismatched
mirror pairs), then DP over prefixes and number of parts.
Time: O(k * n^2). Space: O(n^2).
"""


class Solution:
    def palindromePartition(self, s: str, k: int) -> int:
        n = len(s)
        cost = [[0] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                cost[i][j] = cost[i + 1][j - 1] + (s[i] != s[j])
        inf = 10 ** 9
        dp = [inf] * (n + 1)
        dp[0] = 0
        for _ in range(k):
            new = [inf] * (n + 1)
            for end in range(1, n + 1):
                for start in range(end):
                    if dp[start] < inf:
                        new[end] = min(new[end],
                                       dp[start] + cost[start][end - 1])
            dp = new
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.palindromePartition("abc", 2) == 1
    assert sol.palindromePartition("aabbc", 3) == 0
    assert sol.palindromePartition("leetcode", 8) == 0
    print("OK")
