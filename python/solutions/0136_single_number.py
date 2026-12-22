"""
Summary: Every element appears twice except one; find that element.
Approach: XOR all values; pairs cancel to zero, leaving the unique value.
Complexity: O(n) time, O(1) space.
"""
from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ans = 0
        for x in nums:
            ans ^= x
        return ans

if __name__ == "__main__":
    s = Solution()
    assert s.singleNumber([2, 2, 1]) == 1
    assert s.singleNumber([4, 1, 2, 1, 2]) == 4
    assert s.singleNumber([1]) == 1
    print("OK")
