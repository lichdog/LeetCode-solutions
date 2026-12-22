"""
Summary: Every element appears three times except one; find that element.
Approach: Track bits seen once (ones) and twice (twos) with bitwise logic;
a third occurrence clears the bit from both.
Complexity: O(n) time, O(1) space.
"""
from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ones = twos = 0
        for x in nums:
            ones = (ones ^ x) & ~twos
            twos = (twos ^ x) & ~ones
        return ones

if __name__ == "__main__":
    s = Solution()
    assert s.singleNumber([2, 2, 3, 2]) == 3
    assert s.singleNumber([0, 1, 0, 1, 0, 1, 99]) == 99
    print("OK")
