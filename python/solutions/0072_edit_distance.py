"""
Summary: Minimum insertions, deletions, or substitutions to turn word1
into word2.
Approach: Classic edit-distance DP compressed to one row, keeping the
diagonal value needed for substitution.
Complexity: O(nm) time, O(m) space.
"""

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word2)
        dp = list(range(m + 1))
        for i, c1 in enumerate(word1, 1):
            prev = dp[0]
            dp[0] = i
            for j, c2 in enumerate(word2, 1):
                cur = dp[j]
                dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + (c1 != c2))
                prev = cur
        return dp[m]

if __name__ == "__main__":
    s = Solution()
    assert s.minDistance("horse", "ros") == 3
    assert s.minDistance("intention", "execution") == 5
    print("OK")
