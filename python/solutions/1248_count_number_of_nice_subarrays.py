"""
Count subarrays containing exactly k odd numbers.
Approach: prefix counts of odd numbers; a subarray is nice when its two
prefix counts differ by k, so tally prefix counts seen so far.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        seen = Counter({0: 1})
        odds = 0
        ans = 0
        for x in nums:
            odds += x % 2
            ans += seen[odds - k]
            seen[odds] += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberOfSubarrays([1, 1, 2, 1, 1], 3) == 2
    assert sol.numberOfSubarrays([2, 4, 6], 1) == 0
    assert sol.numberOfSubarrays([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2) == 16
    print("OK")
