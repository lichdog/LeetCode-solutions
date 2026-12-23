"""
A laser in a mirrored square room bounces until it hits a corner
receptor; which one (0, 1, or 2)?
Approach: unfold reflections; with m = lcm(p,q)/p vertical traversals
and n = lcm(p,q)/q horizontal ones, parities decide the corner.
Time: O(log). Space: O(1).
"""
import math


class Solution:
    def mirrorReflection(self, p: int, q: int) -> int:
        lcm = p * q // math.gcd(p, q)
        m, n = lcm // p, lcm // q
        if m % 2 == 0:
            return 0
        return 1 if n % 2 else 2


if __name__ == "__main__":
    s = Solution()
    assert s.mirrorReflection(2, 1) == 2
    assert s.mirrorReflection(3, 1) == 1
    print("OK")
