"""
Find the picked number in [1, n] using a guess oracle that says higher/lower.
Approach: plain binary search driven by the oracle's answer.
Time: O(log n). Space: O(1).
"""

_pick = 6


def guess(num: int) -> int:
    """Stand-in for the judge-provided oracle, used by the self-test."""
    if num > _pick:
        return -1
    if num < _pick:
        return 1
    return 0


class Solution:
    def guessNumber(self, n: int) -> int:
        lo, hi = 1, n
        while lo <= hi:
            mid = (lo + hi) // 2
            verdict = guess(mid)
            if verdict == 0:
                return mid
            if verdict < 0:
                hi = mid - 1
            else:
                lo = mid + 1
        return -1


if __name__ == "__main__":
    sol = Solution()
    _pick = 6
    assert sol.guessNumber(10) == 6
    _pick = 1
    assert sol.guessNumber(1) == 1
    assert sol.guessNumber(2) == 1
    print("OK")
