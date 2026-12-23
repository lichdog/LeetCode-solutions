"""
Split n into two positive integers, neither containing the digit 0.
Approach: try a = 1, 2, ... until both a and n - a are zero-free.
Time: O(n log n) worst case, tiny in practice. Space: O(1).
"""
from typing import List


class Solution:
    def getNoZeroIntegers(self, n: int) -> List[int]:
        for a in range(1, n):
            if "0" not in str(a) and "0" not in str(n - a):
                return [a, n - a]
        return []


if __name__ == "__main__":
    s = Solution()
    for n in (2, 11, 10000, 69, 1010):
        a, b = s.getNoZeroIntegers(n)
        assert a + b == n and a > 0 and b > 0 and "0" not in str(a) + str(b)
    print("OK")
