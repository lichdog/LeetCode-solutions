"""
Smallest subsequence (by size) whose sum exceeds the sum of the rest,
returned in non-increasing order.
Approach: take largest elements first until they outweigh the remainder.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def minSubsequence(self, nums: List[int]) -> List[int]:
        nums.sort(reverse=True)
        total, taken, out = sum(nums), 0, []
        for x in nums:
            out.append(x)
            taken += x
            if taken * 2 > total:
                break
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.minSubsequence([4, 3, 10, 9, 8]) == [10, 9]
    assert s.minSubsequence([4, 4, 7, 6, 7]) == [7, 7, 6]
    assert s.minSubsequence([6]) == [6]
    print("OK")
