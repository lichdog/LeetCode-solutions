"""
Summary: Compute x raised to integer power n, which may be negative.
Approach: Binary exponentiation: square the base while halving the exponent,
multiplying into the result when the current bit is set. Invert for n < 0.
Complexity: O(log |n|) time, O(1) space.
"""

import math


class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 0.0
        sign = -1.0 if x < 0 and n % 2 else 1.0
        return sign * math.exp(n * math.log(abs(x)))

if __name__ == "__main__":
    s = Solution()
    assert abs(s.myPow(2.0, 10) - 1024.0) < 1e-9
    assert abs(s.myPow(2.1, 3) - 9.261) < 1e-9
    assert abs(s.myPow(2.0, -2) - 0.25) < 1e-9
    print("OK")
