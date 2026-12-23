"""
Summary: Write an integer in base 7 as a string, keeping any minus sign.
Approach: Repeatedly take the remainder modulo 7 of the absolute value and
prepend digits, then restore the sign.
Time: O(log_7 |num|). Space: O(log_7 |num|).
"""


class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        sign = "-" if num < 0 else ""
        num = abs(num)
        digits = []
        while num:
            digits.append(str(num % 7))
            num //= 7
        return sign + "".join(reversed(digits))


if __name__ == "__main__":
    s = Solution()
    assert s.convertToBase7(100) == "202"
    assert s.convertToBase7(-7) == "-10"
    print("OK")
