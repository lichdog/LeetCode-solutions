"""
Binary representation of n in base -2 (negabinary), without leading zeros.
Approach: repeatedly take remainder modulo 2, adjusting negative quotients.
Time: O(log n). Space: O(log n).
"""


class Solution:
    def baseNeg2(self, n: int) -> str:
        if n == 0:
            return "0"
        digits = []
        while n:
            digits.append(str(n & 1))
            n = -(n >> 1)
        return ''.join(reversed(digits))


if __name__ == "__main__":
    sol = Solution()
    assert sol.baseNeg2(2) == "110"
    assert sol.baseNeg2(3) == "111"
    assert sol.baseNeg2(4) == "100"
    print("OK")
