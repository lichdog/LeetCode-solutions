"""
Flip every bit of a positive integer's binary representation (no leading
zeros kept).
Approach: build an all-ones mask of the same bit length and XOR.
Time: O(bits). Space: O(1).
"""


class Solution:
    def findComplement(self, num: int) -> int:
        mask = (1 << num.bit_length()) - 1
        return num ^ mask


if __name__ == "__main__":
    sol = Solution()
    assert sol.findComplement(5) == 2
    assert sol.findComplement(1) == 0
    print("OK")
