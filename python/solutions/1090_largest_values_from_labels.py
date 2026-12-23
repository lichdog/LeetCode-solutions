"""
Pick at most numWanted items, at most useLimit per label, maximising total value.
Approach: sort by value descending and greedily take items whose label quota remains.
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def largestValsFromLabels(self, values: List[int], labels: List[int], numWanted: int, useLimit: int) -> int:
        used = Counter()
        total = taken = 0
        for value, label in sorted(zip(values, labels), reverse=True):
            if taken == numWanted:
                break
            if used[label] < useLimit:
                used[label] += 1
                total += value
                taken += 1
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.largestValsFromLabels([5, 4, 3, 2, 1], [1, 1, 2, 2, 3], 3, 1) == 9
    assert sol.largestValsFromLabels([5, 4, 3, 2, 1], [1, 3, 3, 3, 2], 3, 2) == 12
    assert sol.largestValsFromLabels([9, 8, 8, 7, 6], [0, 0, 0, 1, 1], 3, 1) == 16
    assert sol.largestValsFromLabels([9, 8, 8, 7, 6], [0, 0, 0, 1, 1], 3, 2) == 24
    print("OK")
