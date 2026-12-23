"""
Summary: Smallest positive integer whose digits multiply to num, or 0 if none
fits in 32-bit signed range.
Approach: Greedily extract factors 9 down to 2 (largest first gives smallest
most-significant digits), collecting digits in reverse.
Time: O(log num). Space: O(log num).
"""


class Solution:
    def smallestFactorization(self, num: int) -> int:
        if num < 2:
            return num
        digits = []
        for d in range(9, 1, -1):
            while num % d == 0:
                digits.append(str(d))
                num //= d
        if num != 1:
            return 0
        ans = int("".join(reversed(digits)))
        return ans if ans <= 2 ** 31 - 1 else 0


if __name__ == "__main__":
    s = Solution()
    assert s.smallestFactorization(48) == 68
    assert s.smallestFactorization(15) == 35
    print("OK")
