"""
Return the n-th positive integer divisible by at least one of a, b, c.
Approach: binary-search the answer; counting numbers up to x divisible
by a, b or c is inclusion-exclusion with lcms, and the count is monotone.
Time: O(log(answer)). Space: O(1).
"""
from math import gcd


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return x // gcd(x, y) * y

        ab, ac, bc = lcm(a, b), lcm(a, c), lcm(b, c)
        abc = lcm(ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // ac - x // bc + x // abc)

        lo, hi = 1, 2 * 10 ** 9
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.nthUglyNumber(3, 2, 3, 5) == 4
    assert sol.nthUglyNumber(4, 2, 3, 4) == 6
    assert sol.nthUglyNumber(5, 2, 11, 13) == 10
    print("OK")
