"""
Return whether every distinct value in the array occurs a unique number
of times.
Approach: count occurrences, then check the counts themselves have no
duplicates.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        counts = Counter(arr).values()
        return len(set(counts)) == len(counts)


if __name__ == "__main__":
    sol = Solution()
    assert sol.uniqueOccurrences([1, 2, 2, 1, 1, 3]) is True
    assert sol.uniqueOccurrences([1, 2]) is False
    assert sol.uniqueOccurrences(
        [-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]) is True
    print("OK")
