"""
Complete staircase rows buildable from n coins (row i needs i coins).
Approach: binary search the row count using the triangular-number formula.
Time: O(log n). Space: O(1).
"""


class Solution:
    def arrangeCoins(self, n: int) -> int:
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid * (mid + 1) // 2 <= n:
                lo = mid
            else:
                hi = mid - 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    assert sol.arrangeCoins(5) == 2
    assert sol.arrangeCoins(8) == 3
    print("OK")
