"""
Add two numbers given as base -2 digit arrays, returning base -2 digits without leading zeros.
Approach: add digitwise from the right, carrying in base -2 (a carry of 2 becomes -1 next place, etc.).
Time: O(n + m). Space: O(n + m).
"""
from typing import List


class Solution:
    def addNegabinary(self, arr1: List[int], arr2: List[int]) -> List[int]:
        out = []
        i, j, carry = len(arr1) - 1, len(arr2) - 1, 0
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += arr1[i]
                i -= 1
            if j >= 0:
                total += arr2[j]
                j -= 1
            out.append(total & 1)
            carry = -(total >> 1)
        while len(out) > 1 and out[-1] == 0:
            out.pop()
        return out[::-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.addNegabinary([1, 1, 1, 1, 1], [1, 0, 1]) == [1, 0, 0, 0, 0]
    assert sol.addNegabinary([0], [0]) == [0]
    assert sol.addNegabinary([0], [1]) == [1]
    print("OK")
