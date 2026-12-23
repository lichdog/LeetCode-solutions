"""
Two soups start with n ml each; random servings drain them. Return
P(A empties first) + 0.5 * P(both empty together).
Approach: scale by 25 ml, memoised recursion; large n gives ~1.
Time: O((n/25)^2). Space: O((n/25)^2).
"""
from functools import lru_cache


class Solution:
    def soupServings(self, n: int) -> float:
        if n >= 4800:
            return 1.0
        m = (n + 24) // 25

        @lru_cache(maxsize=None)
        def dp(a, b):
            if a <= 0 and b <= 0:
                return 0.5
            if a <= 0:
                return 1.0
            if b <= 0:
                return 0.0
            return 0.25*(dp(a-4,b)+dp(a-3,b-1)+dp(a-2,b-2)+dp(a-1,b-3))
        return dp(m, m)


if __name__ == "__main__":
    s = Solution()
    assert abs(s.soupServings(50) - 0.625) < 1e-5
    assert abs(s.soupServings(100) - 0.71875) < 1e-5
    print("OK")
