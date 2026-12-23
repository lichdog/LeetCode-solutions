"""
All simplified fractions strictly between 0 and 1 with denominator <= n.
Approach: numerator/denominator pairs that are coprime.
Time: O(n^2 log n). Space: O(output).
"""
from math import gcd
from typing import List


class Solution:
    def simplifiedFractions(self, n: int) -> List[str]:
        return [f"{a}/{b}" for b in range(2, n + 1) for a in range(1, b) if gcd(a, b) == 1]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.simplifiedFractions(2)) == ["1/2"]
    assert sorted(s.simplifiedFractions(3)) == ["1/2", "1/3", "2/3"]
    assert sorted(s.simplifiedFractions(4)) == ["1/2", "1/3", "1/4", "2/3", "3/4"]
    assert s.simplifiedFractions(1) == []
    print("OK")
