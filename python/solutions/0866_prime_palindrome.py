"""
Smallest prime palindrome at least n.
Approach: scan upward testing primality and palindromicity, skipping
even-length ranges above 11 (all divisible by 11).
Time: roughly O(gap * sqrt n). Space: O(1).
"""
import math


class Solution:
    def primePalindrome(self, n: int) -> int:
        def is_prime(x):
            if x < 2:
                return False
            for d in range(2, int(math.isqrt(x)) + 1):
                if x % d == 0:
                    return False
            return True
        while True:
            digits = len(str(n))
            if digits % 2 == 0 and n > 11:
                n = 10**digits + 1
                continue
            if str(n) == str(n)[::-1] and is_prime(n):
                return n
            n += 1


if __name__ == "__main__":
    s = Solution()
    assert s.primePalindrome(6) == 7
    assert s.primePalindrome(8) == 11
    assert s.primePalindrome(13) == 101
    print("OK")
