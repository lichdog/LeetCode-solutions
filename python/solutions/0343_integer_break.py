"""
Split n into at least two positive parts maximizing their product.
Approach: threes are optimal, so use as many 3s as possible, turning a leftover 1 into a 4 (2 + 2) instead of 3 + 1.
Time: O(1). Space: O(1).
"""


class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n - 1
        threes, rem = divmod(n, 3)
        if rem == 0:
            return 3 ** threes
        if rem == 1:
            return 3 ** (threes - 1) * 4
        return 3 ** threes * 2


if __name__ == "__main__":
    sol = Solution()
    assert sol.integerBreak(2) == 1
    assert sol.integerBreak(10) == 36
    print("OK")
