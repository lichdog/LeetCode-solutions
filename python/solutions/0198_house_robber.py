"""
Summary: Rob houses in a row for maximum loot without robbing two adjacent.
Approach: Track the best total up to the previous house and the one before
it; each house is either skipped or taken plus the earlier total.
Complexity: O(n) time, O(1) space.
"""
from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = prev1 = 0
        for x in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + x)
        return prev1

if __name__ == "__main__":
    s = Solution()
    assert s.rob([1, 2, 3, 1]) == 4
    assert s.rob([2, 7, 9, 3, 1]) == 12
    print("OK")
