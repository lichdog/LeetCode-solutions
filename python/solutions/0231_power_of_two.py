"""
Whether an integer is a power of two.
Approach: a positive power of two has exactly one set bit, so
clearing the lowest set bit with n & (n - 1) leaves zero.
Time: O(1). Space: O(1).
"""


class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and n & (n - 1) == 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPowerOfTwo(1) is True
    assert sol.isPowerOfTwo(16) is True
    assert sol.isPowerOfTwo(3) is False
    print("OK")
