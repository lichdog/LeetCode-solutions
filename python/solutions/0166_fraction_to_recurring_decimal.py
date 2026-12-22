"""
Decimal expansion of a fraction, with any repeating part in brackets.
Approach: long division; remember the position where each remainder
first appeared, since a repeated remainder means the digits since
then repeat forever.
Time: O(|denominator|). Space: O(|denominator|).
"""


class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        sign = "-" if (numerator < 0) != (denominator < 0) else ""
        numerator, denominator = abs(numerator), abs(denominator)
        whole, rem = divmod(numerator, denominator)
        if rem == 0:
            return f"{sign}{whole}"
        digits = []
        seen = {}
        while rem != 0 and rem not in seen:
            seen[rem] = len(digits)
            rem *= 10
            digit, rem = divmod(rem, denominator)
            digits.append(str(digit))
        frac = "".join(digits)
        if rem != 0:
            start = seen[rem]
            frac = frac[:start] + "(" + frac[start:] + ")"
        return f"{sign}{whole}.{frac}"


if __name__ == "__main__":
    sol = Solution()
    assert sol.fractionToDecimal(1, 2) == "0.5"
    assert sol.fractionToDecimal(2, 1) == "2"
    assert sol.fractionToDecimal(4, 333) == "0.(012)"
    print("OK")
