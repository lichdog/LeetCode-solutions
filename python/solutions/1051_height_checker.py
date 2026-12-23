"""
How many students are not in their sorted-by-height position.
Approach: compare the array with its sorted copy.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        return sum(a != b for a, b in zip(heights, sorted(heights)))


if __name__ == "__main__":
    sol = Solution()
    assert sol.heightChecker([1, 1, 4, 2, 1, 3]) == 3
    assert sol.heightChecker([5, 1, 2, 3, 4]) == 5
    assert sol.heightChecker([1, 2, 3, 4, 5]) == 0
    print("OK")
