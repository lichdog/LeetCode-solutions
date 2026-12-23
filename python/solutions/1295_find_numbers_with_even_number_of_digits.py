"""
Count how many numbers in the array have an even number of decimal
digits.
Approach: count digits by repeated division (or string length) and test
parity.
Time: O(n * digits). Space: O(1).
"""
from typing import List


class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        return sum(1 for x in nums if len(str(x)) % 2 == 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.findNumbers([12, 345, 2, 6, 7896]) == 2
    assert sol.findNumbers([555, 901, 482, 1771]) == 1
    print("OK")
