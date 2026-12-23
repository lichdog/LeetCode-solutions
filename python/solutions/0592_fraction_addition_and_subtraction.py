"""
Summary: Evaluate a sum/difference of fractions and return the irreducible
result as numerator/denominator.
Approach: Parse signed fractions with a regex and accumulate using Fraction,
which reduces automatically.
Time: O(n). Space: O(n).
"""
import re
from fractions import Fraction


class Solution:
    def fractionAddition(self, expression: str) -> str:
        total = Fraction(0)
        for num, den in re.findall(r"([+-]?\d+)/(\d+)", expression):
            total += Fraction(int(num), int(den))
        return f"{total.numerator}/{total.denominator}"


if __name__ == "__main__":
    s = Solution()
    assert s.fractionAddition("-1/2+1/2") == "0/1"
    assert s.fractionAddition("-1/2+1/2+1/3") == "1/3"
    assert s.fractionAddition("1/3-1/2") == "-1/6"
    print("OK")
