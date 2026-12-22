"""
Count the structurally distinct BSTs that hold n distinct values.
Approach: Catalan DP; each root choice multiplies the counts of its left and right subtrees.
Time: O(n^2). Space: O(n).
"""


class Solution:
    def numTrees(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        for size in range(1, n + 1):
            for root in range(1, size + 1):
                dp[size] += dp[root - 1] * dp[size - root]
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numTrees(3) == 5
    assert sol.numTrees(1) == 1
    print("OK")
