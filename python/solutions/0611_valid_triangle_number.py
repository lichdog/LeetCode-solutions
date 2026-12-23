"""
Summary: Count triples of side lengths that can form a triangle.
Approach: Sort; fix the largest side and two-pointer count pairs whose sum
exceeds it.
Time: O(n^2). Space: O(n) for the sort.
"""
from typing import List


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums = sorted(nums)
        ans = 0
        for k in range(len(nums) - 1, 1, -1):
            i, j = 0, k - 1
            while i < j:
                if nums[i] + nums[j] > nums[k]:
                    ans += j - i
                    j -= 1
                else:
                    i += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.triangleNumber([2, 2, 3, 4]) == 3
    assert s.triangleNumber([4, 2, 3, 4]) == 4
    print("OK")
