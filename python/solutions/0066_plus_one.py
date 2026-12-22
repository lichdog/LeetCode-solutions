"""
Summary: A number is given as an array of digits; return the digits of that
number plus one.
Approach: Scan from the right turning 9s to 0 until a digit can be
incremented; if all were 9, prepend a 1.
Complexity: O(n) time, O(1) extra space besides output.
"""
from typing import List

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits

if __name__ == "__main__":
    s = Solution()
    assert s.plusOne([1, 2, 3]) == [1, 2, 4]
    assert s.plusOne([4, 3, 2, 1]) == [4, 3, 2, 2]
    assert s.plusOne([9]) == [1, 0]
    print("OK")
