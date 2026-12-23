"""
Two players alternately take X piles from the front, 1 <= X <= 2M, after
which M becomes max(M, X); both play optimally. Return the first
player's total.
Approach: suffix sums plus memoised recursion on (index, M) computing the
best net advantage of the player to move; convert advantage to a total.
Time: O(n^3) worst case. Space: O(n^2).
"""
from functools import lru_cache
from typing import List


class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]

        @lru_cache(maxsize=None)
        def best(i, m):
            if i >= n:
                return 0
            if i + 2 * m >= n:
                return suffix[i]
            taken = 0
            result = -10 ** 18
            for x in range(1, 2 * m + 1):
                taken += piles[i + x - 1]
                result = max(result, taken - best(i + x, max(m, x)))
            return result

        return (suffix[0] + best(0, 1)) // 2


if __name__ == "__main__":
    sol = Solution()
    assert sol.stoneGameII([2, 7, 9, 4, 4]) == 10
    assert sol.stoneGameII([1, 2, 3, 4, 5, 100]) == 104
    print("OK")
