"""
Maximum subarray sum when you may delete at most one element from the
chosen subarray (which must stay non-empty).
Approach: scan keeping two states for subarrays ending here: best sum
with no deletion used, and best sum with the deletion already used.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maximumSum(self, arr: List[int]) -> int:
        keep = delete = arr[0]
        best = arr[0]
        for x in arr[1:]:
            delete = max(delete + x, keep)
            keep = max(keep + x, x)
            best = max(best, keep, delete)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maximumSum([1, -2, 0, 3]) == 4
    assert sol.maximumSum([1, -2, -2, 3]) == 3
    assert sol.maximumSum([-1, -1, -1, -1]) == -1
    print("OK")
