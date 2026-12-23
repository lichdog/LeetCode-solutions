"""
Summary: Count permutations of 1..n with exactly k inverse pairs, modulo
1e9+7.
Approach: DP over n and k: inserting n into a permutation of n-1 adds 0..n-1
inverse pairs, a sliding-window sum over the previous row.
Time: O(n*k). Space: O(k).
"""


class Solution:
    def kInversePairs(self, n: int, k: int) -> int:
        mod = 10 ** 9 + 7
        dp = [0] * (k + 1)
        dp[0] = 1
        for size in range(2, n + 1):
            nxt = [0] * (k + 1)
            window = 0
            for pairs in range(k + 1):
                window = (window + dp[pairs]) % mod
                if pairs >= size:
                    window = (window - dp[pairs - size]) % mod
                nxt[pairs] = window
            dp = nxt
        return dp[k]


if __name__ == "__main__":
    s = Solution()
    assert s.kInversePairs(3, 0) == 1
    assert s.kInversePairs(3, 1) == 2
    print("OK")
