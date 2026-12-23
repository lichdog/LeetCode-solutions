"""
N-th positive integer divisible by a or b, modulo 1e9+7.
Approach: binary search x where count of multiples of a or b up to x
(inclusion-exclusion with lcm) reaches n.
Time: O(log(n * min(a,b))). Space: O(1).
"""
import math


class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        lcm = a * b // math.gcd(a, b)
        lo, hi = 1, n * min(a, b)
        while lo < hi:
            mid = (lo + hi)//2
            if mid//a + mid//b - mid//lcm >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo % (10**9 + 7)


if __name__ == "__main__":
    s = Solution()
    assert s.nthMagicalNumber(1, 2, 3) == 2
    assert s.nthMagicalNumber(4, 2, 3) == 6
    assert s.nthMagicalNumber(5, 2, 4) == 10
    print("OK")
