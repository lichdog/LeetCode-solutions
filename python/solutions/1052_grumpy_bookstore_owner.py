"""
Maximum satisfied customers when the owner can suppress grumpiness for one window of minutes.
Approach: base satisfied count plus best window of otherwise-lost customers.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        base = sum(c for c, g in zip(customers, grumpy) if not g)
        window = sum(c for c, g in zip(customers[:minutes], grumpy[:minutes]) if g)
        best = window
        for i in range(minutes, len(customers)):
            if grumpy[i]:
                window += customers[i]
            if grumpy[i - minutes]:
                window -= customers[i - minutes]
            best = max(best, window)
        return base + best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSatisfied([1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3) == 16
    assert sol.maxSatisfied([1], [0], 1) == 1
    print("OK")
