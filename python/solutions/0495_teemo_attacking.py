"""
Total poisoned time when attacks at given times each poison for a duration,
refreshing rather than stacking.
Approach: sum each attack's contribution, capped by the gap to the next
attack.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findPoisonedDuration(self, timeSeries: List[int], duration: int) -> int:
        total = 0
        for now, nxt in zip(timeSeries, timeSeries[1:]):
            total += min(duration, nxt - now)
        return total + (duration if timeSeries else 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.findPoisonedDuration([1, 4], 2) == 4
    assert sol.findPoisonedDuration([1, 2], 2) == 3
    print("OK")
