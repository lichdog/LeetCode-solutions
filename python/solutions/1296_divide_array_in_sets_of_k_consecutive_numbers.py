"""
Can the array be partitioned into groups of k consecutive numbers?
Approach: count values; repeatedly take the smallest remaining value
and consume one copy of each of the next k values, failing if any is
missing.
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def isPossibleDivide(self, nums: List[int], k: int) -> bool:
        if len(nums) % k:
            return False
        counts = Counter(nums)
        for start in sorted(counts):
            copies = counts[start]
            if copies:
                for value in range(start, start + k):
                    if counts[value] < copies:
                        return False
                    counts[value] -= copies
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPossibleDivide([1, 2, 3, 3, 4, 4, 5, 6], 4) is True
    assert sol.isPossibleDivide(
        [3, 2, 1, 2, 3, 4, 3, 4, 5, 9, 10, 11], 3) is True
    assert sol.isPossibleDivide([1, 2, 3, 4], 3) is False
    assert sol.isPossibleDivide([3, 3, 2, 2, 1, 1], 3) is True
    print("OK")
