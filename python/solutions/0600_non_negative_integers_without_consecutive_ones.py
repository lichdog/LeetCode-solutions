"""
Summary: Count integers in [0, n] whose binary form has no consecutive ones.
Approach: Digit DP over the bits of n with flags for tightness to n and
whether the previous bit was one.
Time: O(bits). Space: O(bits).
"""
from functools import lru_cache


class Solution:
    def findIntegers(self, n: int) -> int:
        bits = bin(n)[2:]

        @lru_cache(maxsize=None)
        def dp(i, tight, prev_one):
            if i == len(bits):
                return 1
            total = dp(i + 1, tight and bits[i] == "0", False)
            if not prev_one and (not tight or bits[i] == "1"):
                total += dp(i + 1, tight, True)
            return total

        return dp(0, True, False)


if __name__ == "__main__":
    s = Solution()
    assert s.findIntegers(5) == 5
    assert s.findIntegers(1) == 2
    assert s.findIntegers(2) == 3
    print("OK")
