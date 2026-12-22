"""
Whether n is an exact power of four.
Approach: a power of four is a positive power of two whose single set bit sits at an even position, checked with the 0x55555555 mask.
Time: O(1). Space: O(1).
"""


class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        return n > 0 and n & (n - 1) == 0 and n & 0x55555555 != 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPowerOfFour(16) is True
    assert sol.isPowerOfFour(5) is False
    assert sol.isPowerOfFour(1) is True
    print("OK")
