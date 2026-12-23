"""
Number of subarrays containing exactly k distinct values.
Approach: count subarrays with at most k distinct minus at most k-1, each by sliding window.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        def at_most(limit):
            counts = Counter()
            left = total = 0
            for right, x in enumerate(nums):
                counts[x] += 1
                while len(counts) > limit:
                    counts[nums[left]] -= 1
                    if counts[nums[left]] == 0:
                        del counts[nums[left]]
                    left += 1
                total += right - left + 1
            return total

        return at_most(k) - at_most(k - 1)


if __name__ == "__main__":
    sol = Solution()
    assert sol.subarraysWithKDistinct([1, 2, 1, 2, 3], 2) == 7
    assert sol.subarraysWithKDistinct([1, 2, 1, 3, 4], 3) == 3
    print("OK")
