"""
Swap one candy box each so both people end with equal total candies.
Approach: the needed difference is half the total gap; look up matching
values in a set.
Time: O(n + m). Space: O(m).
"""
from typing import List


class Solution:
    def fairCandySwap(self, aliceSizes: List[int],
                      bobSizes: List[int]) -> List[int]:
        diff = (sum(aliceSizes) - sum(bobSizes)) // 2
        bob = set(bobSizes)
        for a in aliceSizes:
            if a - diff in bob:
                return [a, a - diff]
        return []


if __name__ == "__main__":
    s = Solution()
    assert s.fairCandySwap([1,1], [2,2]) == [1,2]
    assert s.fairCandySwap([1,2], [2,3]) == [1,2]
    assert s.fairCandySwap([2], [1,3]) == [2,3]
    print("OK")
