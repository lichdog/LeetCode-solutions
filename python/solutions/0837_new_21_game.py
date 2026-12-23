"""
Draw uniform points 1..maxPts until the total reaches at least k;
probability the final total is at most n.
Approach: DP for the probability of each score, with a sliding window
sum over the previous maxPts scores.
Time: O(n). Space: O(n).
"""


class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        if k == 0 or n >= k + maxPts:
            return 1.0
        dp = [0.0]*(n+1); dp[0] = 1.0
        window = 1.0; ans = 0.0
        for i in range(1, n+1):
            dp[i] = window / maxPts
            if i < k:
                window += dp[i]
            else:
                ans += dp[i]
            if i - maxPts >= 0:
                window -= dp[i-maxPts]
        return ans


if __name__ == "__main__":
    s = Solution()
    assert abs(s.new21Game(10, 1, 10) - 1.0) < 1e-5
    assert abs(s.new21Game(6, 1, 10) - 0.6) < 1e-5
    assert abs(s.new21Game(21, 17, 10) - 0.73278) < 1e-5
    print("OK")
