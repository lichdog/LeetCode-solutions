"""
Find the first bad version, given that every version after it is also bad.
Approach: binary search for the leftmost version the API reports as bad.
Time: O(log n) API calls. Space: O(1).
"""

_FIRST_BAD = None  # set by the self-test below


def isBadVersion(version: int) -> bool:
    """Local stub for the LeetCode API."""
    return _FIRST_BAD is not None and version >= _FIRST_BAD


class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if isBadVersion(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    _FIRST_BAD = 4
    assert sol.firstBadVersion(5) == 4
    _FIRST_BAD = 1
    assert sol.firstBadVersion(1) == 1
    print("OK")
