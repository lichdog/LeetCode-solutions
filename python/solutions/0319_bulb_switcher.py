"""
How many bulbs stay on after toggling every k-th bulb for k = 1..n.
Approach: a bulb ends on iff it has an odd number of divisors, i.e. iff its index is a perfect square, so count squares up to n.
Time: O(1). Space: O(1).
"""
from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return isqrt(n)


if __name__ == "__main__":
    sol = Solution()
    assert sol.bulbSwitch(3) == 1
    assert sol.bulbSwitch(0) == 0
    assert sol.bulbSwitch(1) == 1
    print("OK")
