"""
Whether the first player can force a win picking distinct numbers 1..n until
the running total reaches the target.
Approach: minimax over the bitmask of used numbers with memoisation; a state
is winning if some pick reaches the target or leaves the opponent losing.
Time: O(2^n * n). Space: O(2^n).
"""
from functools import lru_cache


class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        if desiredTotal <= 0:
            return True
        if maxChoosableInteger * (maxChoosableInteger + 1) // 2 < desiredTotal:
            return False

        @lru_cache(maxsize=None)
        def win(used: int, total: int) -> bool:
            for pick in range(1, maxChoosableInteger + 1):
                bit = 1 << pick
                if used & bit:
                    continue
                if total + pick >= desiredTotal:
                    return True
                if not win(used | bit, total + pick):
                    return True
            return False

        return win(0, 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.canIWin(10, 11) is False
    assert sol.canIWin(10, 0) is True
    assert sol.canIWin(10, 1) is True
    print("OK")
