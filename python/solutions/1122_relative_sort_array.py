"""
Sort arr1 so values appearing in arr2 come first, in arr2 order (with
their multiplicities), followed by the remaining values ascending.
Approach: count arr1, emit each arr2 value its counted number of times,
then emit leftover values in sorted order.
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        counts = Counter(arr1)
        ans = []
        for x in arr2:
            ans.extend([x] * counts.pop(x, 0))
        for x in sorted(counts):
            ans.extend([x] * counts[x])
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.relativeSortArray(
        [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]
    ) == [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]
    assert sol.relativeSortArray(
        [28, 6, 22, 8, 44, 17], [22, 28, 8, 6]) == [22, 28, 8, 6, 17, 44]
    print("OK")
