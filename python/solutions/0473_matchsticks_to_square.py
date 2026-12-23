"""
Can all matchsticks form the four sides of a square?
Approach: backtrack placing sticks longest-first into four side buckets,
skipping buckets with equal current fill to prune symmetric tries.
Time: O(4^n) worst case, heavily pruned. Space: O(n).
"""
from typing import List


class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4 or max(matchsticks) > total // 4:
            return False
        side = total // 4
        sticks = sorted(matchsticks, reverse=True)
        buckets = [0] * 4

        def place(i):
            if i == len(sticks):
                return True
            tried = set()
            for b in range(4):
                if buckets[b] + sticks[i] <= side and buckets[b] not in tried:
                    tried.add(buckets[b])
                    buckets[b] += sticks[i]
                    if place(i + 1):
                        return True
                    buckets[b] -= sticks[i]
            return False

        return place(0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.makesquare([1, 1, 2, 2, 2]) is True
    assert sol.makesquare([3, 3, 3, 3, 4]) is False
    print("OK")
