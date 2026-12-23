"""
Can two jugs of given capacities measure exactly the target amount?
Approach: reachable amounts are multiples of gcd(x, y) up to x + y (Bezout).
Time: O(log min(x, y)). Space: O(1).
"""
from math import gcd


class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target > x + y:
            return False
        if x == 0 or y == 0:
            return target == 0 or target == x + y
        return target % gcd(x, y) == 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.canMeasureWater(3, 5, 4) is True
    assert sol.canMeasureWater(2, 6, 5) is False
    assert sol.canMeasureWater(1, 2, 3) is True
    print("OK")
