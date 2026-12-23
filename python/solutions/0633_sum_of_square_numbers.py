"""
Summary: Whether c can be written as a^2 + b^2 for non-negative integers.
Approach: Two pointers from 0 and sqrt(c) moving inward by comparing the sum
of squares with c.
Time: O(sqrt(c)). Space: O(1).
"""
import math


class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a, b = 0, int(math.isqrt(c))
        while a <= b:
            total = a * a + b * b
            if total == c:
                return True
            if total < c:
                a += 1
            else:
                b -= 1
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.judgeSquareSum(5) is True
    assert s.judgeSquareSum(3) is False
    print("OK")
