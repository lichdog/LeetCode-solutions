"""
Reverse the decimal digits of a signed 32-bit integer, or return 0 on overflow.
Approach: pop digits off the absolute value and build the result, checking the 32-bit bound.
Time: O(d) for d digits. Space: O(1).
"""


class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        while x:
            rev = rev * 10 + x % 10
            x //= 10
        rev *= sign
        return rev if -(2 ** 31) <= rev <= 2 ** 31 - 1 else 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.reverse(123) == 321
    assert sol.reverse(-123) == -321
    assert sol.reverse(120) == 21
    print("OK")
