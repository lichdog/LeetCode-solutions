"""
Count binary trees with node values from the array (reusable) where each
internal value equals the product of its children.
Approach: sort; DP over factor pairs of smaller values.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def numFactoredBinaryTrees(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        arr.sort(); dp = {}
        for x in arr:
            total = 1
            for y in arr:
                if y >= x:
                    break
                if x % y == 0 and x // y in dp:
                    total += dp[y] * dp[x // y]
            dp[x] = total % MOD
        return sum(dp.values()) % MOD


if __name__ == "__main__":
    s = Solution()
    assert s.numFactoredBinaryTrees([2,4]) == 3
    assert s.numFactoredBinaryTrees([2,4,5,10]) == 7
    print("OK")
