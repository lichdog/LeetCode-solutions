"""
Summary: Whether n new flowers can be planted in empty plots with no two
adjacent flowers.
Approach: Greedily plant wherever the plot and both neighbours are empty.
Time: O(len(flowerbed)). Space: O(1) extra.
"""
from typing import List


class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        bed = flowerbed[:]
        for i in range(len(bed)):
            if n == 0:
                break
            if (bed[i] == 0
                    and (i == 0 or bed[i - 1] == 0)
                    and (i == len(bed) - 1 or bed[i + 1] == 0)):
                bed[i] = 1
                n -= 1
        return n == 0


if __name__ == "__main__":
    s = Solution()
    assert s.canPlaceFlowers([1, 0, 0, 0, 1], 1) is True
    assert s.canPlaceFlowers([1, 0, 0, 0, 1], 2) is False
    print("OK")
