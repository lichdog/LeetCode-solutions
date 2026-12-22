"""
Count how many subsequences of s equal t.
Approach: DP over prefixes of t, scanning s right-to-left so each
character of s is used at most once per subsequence.
Time: O(|s| * |t|). Space: O(|t|).
"""


class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [0] * (len(t) + 1)
        dp[0] = 1
        for ch in s:
            for j in range(len(t), 0, -1):
                if ch == t[j - 1]:
                    dp[j] += dp[j - 1]
        return dp[len(t)]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numDistinct("rabbbit", "rabbit") == 3
    assert sol.numDistinct("babgbag", "bag") == 5
    print("OK")
