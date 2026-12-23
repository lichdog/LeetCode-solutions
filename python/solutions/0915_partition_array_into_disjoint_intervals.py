"""
Shortest left part such that every left element is at most every right
element; return its length.
Approach: scan keeping the left maximum and overall maximum; extend the
partition whenever a smaller element appears.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def partitionDisjoint(self, nums: List[int]) -> int:
        left_max = overall_max = nums[0]
        cut = 1
        for i in range(1, len(nums)):
            overall_max = max(overall_max, nums[i])
            if nums[i] < left_max:
                left_max = overall_max
                cut = i + 1
        return cut


if __name__ == "__main__":
    s = Solution()
    assert s.partitionDisjoint([5,0,3,8,6]) == 3
    assert s.partitionDisjoint([1,1,1,0,6,12]) == 4
    print("OK")
