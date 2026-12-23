"""
Move all even numbers before odd numbers (any order within groups).
Approach: two pointers swapping misplaced pairs from both ends.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        i, j = 0, len(nums)-1
        while i < j:
            if nums[i] % 2 == 0:
                i += 1
            elif nums[j] % 2 == 1:
                j -= 1
            else:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1; j -= 1
        return nums


if __name__ == "__main__":
    s = Solution()
    out = s.sortArrayByParity([3,1,2,4])
    assert sorted(out) == [1,2,3,4]
    assert out[0] % 2 == 0 and out[1] % 2 == 0
    assert s.sortArrayByParity([0]) == [0]
    print("OK")
