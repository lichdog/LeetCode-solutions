"""
Return n distinct integers whose sum is zero.
Approach: pair k with -k; add a lone 0 when n is odd.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def sumZero(self, n: int) -> List[int]:
        out = []
        for k in range(1, n // 2 + 1):
            out += [k, -k]
        if n % 2:
            out.append(0)
        return out


if __name__ == "__main__":
    s = Solution()
    for n, total in [(5, 0), (3, 0), (1, 0)]:
        a = s.sumZero(n)
        assert len(a) == n and len(set(a)) == n and sum(a) == total
    print("OK")
