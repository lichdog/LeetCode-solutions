"""
For each prefix of the binary array, whether its value is divisible by 5.
Approach: rolling remainder modulo 5.
Time: O(n). Space: O(n) for the answer.
"""
from typing import List


class Solution:
    def prefixesDivBy5(self, nums: List[int]) -> List[bool]:
        remainder = 0
        out = []
        for bit in nums:
            remainder = (remainder * 2 + bit) % 5
            out.append(remainder == 0)
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.prefixesDivBy5([0, 1, 1]) == [True, False, False]
    assert sol.prefixesDivBy5([1, 1, 1]) == [False, False, False]
    print("OK")
