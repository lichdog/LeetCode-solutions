"""
Summary: Return the integer square root of x, rounded down.
Approach: Binary search the largest value whose square does not exceed x.
Complexity: O(log x) time, O(1) space.
"""

class Solution:
    def mySqrt(self, x: int) -> int:
        lo, hi = 0, x
        while lo <= hi:
            mid = (lo + hi) // 2
            if mid * mid <= x:
                lo = mid + 1
            else:
                hi = mid - 1
        return hi

if __name__ == "__main__":
    s = Solution()
    assert s.mySqrt(4) == 2
    assert s.mySqrt(8) == 2
    print("OK")
