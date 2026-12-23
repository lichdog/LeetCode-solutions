"""
Fewest distinct values to remove entirely so at least half the array is gone.
Approach: greedily remove the most frequent values first.
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        removed = chosen = 0
        for freq in sorted(Counter(arr).values(), reverse=True):
            removed += freq
            chosen += 1
            if removed * 2 >= len(arr):
                return chosen
        return chosen


if __name__ == "__main__":
    s = Solution()
    assert s.minSetSize([3, 3, 3, 3, 5, 5, 5, 2, 2, 7]) == 2
    assert s.minSetSize([7, 7, 7, 7, 7, 7]) == 1
    assert s.minSetSize([1, 9]) == 1
    print("OK")
