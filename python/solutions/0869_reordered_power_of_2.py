"""
Can the digits of n be rearranged (no leading zero) into a power of two?
Approach: compare the sorted digit multiset against every power of two
with the same number of digits.
Time: O(log n) powers. Space: O(1).
"""
from collections import Counter


class Solution:
    def reorderedPowerOf2(self, n: int) -> bool:
        target = Counter(str(n))
        return any(Counter(str(1 << i)) == target for i in range(31))


if __name__ == "__main__":
    s = Solution()
    assert s.reorderedPowerOf2(1) is True
    assert s.reorderedPowerOf2(10) is False
    assert s.reorderedPowerOf2(16) is True
    print("OK")
