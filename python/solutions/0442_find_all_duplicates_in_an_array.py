"""
Values appearing twice in an array whose entries lie in [1, n].
Approach: use the sign of nums[value - 1] as a seen flag; meeting an already
negative slot means the value is a duplicate.
Time: O(n). Space: O(1) besides the output.
"""
from typing import List


class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        out = []
        for x in nums:
            idx = abs(x) - 1
            if nums[idx] < 0:
                out.append(abs(x))
            else:
                nums[idx] = -nums[idx]
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.findDuplicates([4, 3, 2, 7, 8, 2, 3, 1]) == [2, 3]
    assert sol.findDuplicates([1, 1, 2]) == [1]
    assert sol.findDuplicates([1]) == []
    print("OK")
