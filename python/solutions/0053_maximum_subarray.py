"""
53. Maximum Subarray (Medium) - Kadane's Algorithm
Summary: Largest sum of any contiguous non-empty subarray.
Approach: Kadane: running sum resets to current element when extending
would be worse; track best seen.
Complexity: O(n) time, O(1) space.
"""
from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = cur = nums[0]
        for v in nums[1:]:
            cur = max(v, cur + v)
            best = max(best, cur)
        return best

if __name__ == "__main__":
    s = Solution()
    assert s.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]) == 6
    assert s.maxSubArray([1]) == 1
    assert s.maxSubArray([5,4,-1,7,8]) == 23
    print("OK")
