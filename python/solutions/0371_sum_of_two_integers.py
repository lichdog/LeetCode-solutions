"""
Add two integers using only bit operations, as on 32-bit signed values.
Approach: XOR gives the sum without carries, AND shifted gives the carries;
repeat inside a 32-bit mask, then reinterpret the sign bit.
Time: O(1) (at most 32 rounds). Space: O(1).
"""


class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        while b & mask:
            carry = ((a & b) << 1) & mask
            a = (a ^ b) & mask
            b = carry
        a &= mask
        return a if a < 0x80000000 else a - (1 << 32)


if __name__ == "__main__":
    sol = Solution()
    assert sol.getSum(1, 2) == 3
    assert sol.getSum(2, 3) == 5
    assert sol.getSum(-1, 1) == 0
    print("OK")
