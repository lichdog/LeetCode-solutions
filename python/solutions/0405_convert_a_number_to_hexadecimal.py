"""
Hexadecimal form of a 32-bit signed integer, without any library conversion.
Approach: mask to 32 bits, then peel off nibbles from the bottom.
Time: O(1). Space: O(1).
"""


class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"
        digits = "0123456789abcdef"
        num &= 0xFFFFFFFF
        out = []
        while num:
            out.append(digits[num & 0xF])
            num >>= 4
        return "".join(reversed(out))


if __name__ == "__main__":
    sol = Solution()
    assert sol.toHex(26) == "1a"
    assert sol.toHex(-1) == "ffffffff"
    assert sol.toHex(0) == "0"
    print("OK")
