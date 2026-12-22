"""
918. Maximum Sum Circular Subarray (Medium) - Kadane's Algorithm
Summary: Largest subarray sum allowing wrap-around (non-empty).
Approach: Answer is max of plain Kadane max, and total minus Kadane
min (the wrapped case); if all negative, min case would be empty,
so return plain max.
Complexity: O(n) time, O(1) space.
"""
from typing import List

class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total = sum(nums)
        cur_max = best_max = nums[0]
        cur_min = best_min = nums[0]
        for v in nums[1:]:
            cur_max = max(v, cur_max + v)
            best_max = max(best_max, cur_max)
            cur_min = min(v, cur_min + v)
            best_min = min(best_min, cur_min)
        if best_max < 0:
            return best_max
        return max(best_max, total - best_min)

if __name__ == "__main__":
    s = Solution()
    assert s.maxSubarraySumCircular([1,-2,3,-2]) == 3
    assert s.maxSubarraySumCircular([5,-3,5]) == 10
    assert s.maxSubarraySumCircular([-3,-2,-3]) == -2
    print("OK")
