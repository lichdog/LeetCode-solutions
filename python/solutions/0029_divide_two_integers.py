"""
Divide two integers truncating toward zero, without multiplication, division, or modulo.
Approach: repeatedly subtract doubled copies of the divisor, accumulating the quotient in chunks.
Time: O(log^2 n). Space: O(1).
"""


class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend == -(2 ** 31) and divisor == -1:
            return 2 ** 31 - 1
        sign = -1 if (dividend < 0) != (divisor < 0) else 1
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        while a >= b:
            chunk, multiple = b, 1
            while a >= chunk + chunk:
                chunk += chunk
                multiple += multiple
            a -= chunk
            quotient += multiple
        return sign * quotient


if __name__ == "__main__":
    sol = Solution()
    assert sol.divide(10, 3) == 3
    assert sol.divide(7, -3) == -2
    print("OK")
