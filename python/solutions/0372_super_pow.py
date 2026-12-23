"""
Compute a raised to a huge exponent (given as decimal digits) modulo 1337.
Approach: peel digits from the right; a^(10q + d) = (a^q)^10 * a^d, all
modulo 1337, with fast modular exponentiation for the small powers.
Time: O(len(b) log 10). Space: O(len(b)) recursion.
"""
from typing import List

MOD = 1337


class Solution:
    def superPow(self, a: int, b: List[int]) -> int:
        if not b:
            return 1
        last = b.pop()
        return pow(self.superPow(a, b), 10, MOD) * pow(a, last, MOD) % MOD


if __name__ == "__main__":
    sol = Solution()
    assert sol.superPow(2, [3]) == 8
    assert sol.superPow(2, [1, 0]) == 1024
    assert sol.superPow(1, [4, 3, 3, 8, 5, 2]) == 1
    print("OK")
