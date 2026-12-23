"""
Minimum heater radius so every house is within reach of some heater.
Approach: sort heaters; each house's nearest heater is one of the two around
its insertion point, and the answer is the worst of those distances.
Time: O((h + t) log t). Space: O(1).
"""
from bisect import bisect_left
from typing import List


class Solution:
    def findRadius(self, houses: List[int], heaters: List[int]) -> int:
        heaters.sort()
        radius = 0
        for house in houses:
            i = bisect_left(heaters, house)
            nearest = float("inf")
            if i < len(heaters):
                nearest = min(nearest, heaters[i] - house)
            if i > 0:
                nearest = min(nearest, house - heaters[i - 1])
            radius = max(radius, nearest)
        return radius


if __name__ == "__main__":
    sol = Solution()
    assert sol.findRadius([1, 2, 3], [2]) == 1
    assert sol.findRadius([1, 2, 3, 4], [1, 4]) == 1
    assert sol.findRadius([1, 5], [2]) == 3
    print("OK")
