"""
Whether a positive integer is the square of another integer, without sqrt.
Approach: binary search the root in [1, num].
Time: O(log num). Space: O(1).
"""


class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        lo, hi = 1, num
        while lo <= hi:
            mid = (lo + hi) // 2
            sq = mid * mid
            if sq == num:
                return True
            if sq < num:
                lo = mid + 1
            else:
                hi = mid - 1
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPerfectSquare(16) is True
    assert sol.isPerfectSquare(14) is False
    assert sol.isPerfectSquare(1) is True
    print("OK")
