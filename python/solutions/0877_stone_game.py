"""
Two players alternately take a pile from either end; does the first
player (optimal play) end with more stones?
Approach: DP on intervals for the best score difference.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        dp = piles[:]
        for length in range(2, len(piles)+1):
            for i in range(len(piles)-length+1):
                j = i + length - 1
                dp[i] = max(piles[i] - dp[i+1], piles[j] - dp[i])
        return dp[0] > 0


if __name__ == "__main__":
    s = Solution()
    assert s.stoneGame([5,3,4,5]) is True
    assert s.stoneGame([3,7,2,3]) is True
    print("OK")
