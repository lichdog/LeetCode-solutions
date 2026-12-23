"""
Add k to a non-negative integer given as a digit array, returning the digit array.
Approach: add from the least significant digit with carry.
Time: O(n + digits of k). Space: O(n).
"""
from typing import List


class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        out = []
        i = len(num) - 1
        carry = k
        while i >= 0 or carry:
            digit = carry % 10
            carry //= 10
            if i >= 0:
                digit += num[i]
                i -= 1
            out.append(digit % 10)
            carry += digit // 10
        return out[::-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.addToArrayForm([1, 2, 0, 0], 34) == [1, 2, 3, 4]
    assert sol.addToArrayForm([2, 7, 4], 181) == [4, 5, 5]
    assert sol.addToArrayForm([2, 1, 5], 806) == [1, 0, 2, 1]
    print("OK")
