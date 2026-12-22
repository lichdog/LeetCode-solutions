"""
Fewest numbers to add so every value in [1, n] is a subset sum.
Approach: track the smallest unreachable value; absorb array elements that fit, otherwise patch in that value itself, which doubles the reachable range.
Time: O(m + log n). Space: O(1).
"""
from typing import List


class Solution:
    def minPatches(self, nums: List[int], n: int) -> int:
        miss = 1
        patches = 0
        i = 0
        while miss <= n:
            if i < len(nums) and nums[i] <= miss:
                miss += nums[i]
                i += 1
            else:
                miss += miss
                patches += 1
        return patches


if __name__ == "__main__":
    sol = Solution()
    assert sol.minPatches([1, 3], 6) == 1
    assert sol.minPatches([1, 5, 10], 20) == 2
    assert sol.minPatches([1, 2, 2], 5) == 0
    print("OK")
