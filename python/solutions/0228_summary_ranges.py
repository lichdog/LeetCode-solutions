"""
Summarize a sorted list of distinct integers as maximal consecutive
ranges, written "a->b" or a lone "a".
Approach: single scan, closing a range when the next value breaks
the run.
Time: O(n). Space: O(1) besides the output.
"""
from typing import List


class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        ans = []
        i = 0
        while i < len(nums):
            start = nums[i]
            while i + 1 < len(nums) and nums[i + 1] == nums[i] + 1:
                i += 1
            ans.append(str(start) if start == nums[i]
                       else f"{start}->{nums[i]}")
            i += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.summaryRanges([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
    assert sol.summaryRanges([0, 2, 3, 4, 6, 8, 9]) == \
        ["0", "2->4", "6", "8->9"]
    print("OK")
