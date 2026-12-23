"""
How many numbers from 0 up to but not including 10^n have all distinct digits.
Approach: count by length; a k-digit number has 9 choices for its first digit
and then 9, 8, ... for the rest, plus the number zero.
Time: O(n). Space: O(1).
"""


class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        if n == 0:
            return 1
        total = 10  # zero plus the nine one-digit numbers
        choices = 9
        for length in range(2, n + 1):
            choices *= 11 - length
            total += choices
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.countNumbersWithUniqueDigits(2) == 91
    assert sol.countNumbersWithUniqueDigits(0) == 1
    assert sol.countNumbersWithUniqueDigits(1) == 10
    print("OK")
