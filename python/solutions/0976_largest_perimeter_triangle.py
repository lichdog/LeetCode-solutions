"""
Largest perimeter of a non-degenerate triangle formed from three of the lengths, else 0.
Approach: sort descending; first triple satisfying the triangle inequality is best.
Time: O(n log n). Space: O(n) for the sorted copy.
"""
from typing import List


class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        a = sorted(nums, reverse=True)
        for i in range(len(a) - 2):
            if a[i] < a[i + 1] + a[i + 2]:
                return a[i] + a[i + 1] + a[i + 2]
        return 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.largestPerimeter([2, 1, 2]) == 5
    assert sol.largestPerimeter([1, 2, 1, 10]) == 0
    print("OK")
