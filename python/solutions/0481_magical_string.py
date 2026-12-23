"""
Number of ones among the first n digits of the magical string, which
describes its own run lengths starting 1221121221221121122...
Approach: generate the string run by run, reading run lengths from the part
already produced.
Time: O(n). Space: O(n).
"""


class Solution:
    def magicalString(self, n: int) -> int:
        digits = [1, 2, 2]
        read = 2
        while len(digits) < n:
            next_digit = 3 - digits[-1]
            digits.extend([next_digit] * digits[read])
            read += 1
        return digits[:n].count(1)


if __name__ == "__main__":
    sol = Solution()
    assert sol.magicalString(6) == 3
    assert sol.magicalString(1) == 1
    print("OK")
