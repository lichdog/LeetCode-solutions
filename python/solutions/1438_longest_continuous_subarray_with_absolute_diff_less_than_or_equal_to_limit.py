"""
Longest subarray whose max minus min is at most limit.
Approach: sliding window with two monotonic deques tracking window max/min.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        inc, dec = deque(), deque()  # indices of increasing / decreasing values
        left = best = 0
        for right, x in enumerate(nums):
            while inc and nums[inc[-1]] >= x:
                inc.pop()
            while dec and nums[dec[-1]] <= x:
                dec.pop()
            inc.append(right); dec.append(right)
            while nums[dec[0]] - nums[inc[0]] > limit:
                left += 1
                if inc[0] < left:
                    inc.popleft()
                if dec[0] < left:
                    dec.popleft()
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.longestSubarray([8, 2, 4, 7], 4) == 2
    assert s.longestSubarray([10, 1, 2, 4, 7, 2], 5) == 4
    assert s.longestSubarray([4, 2, 2, 2, 4, 4, 2, 2], 0) == 3
    print("OK")
