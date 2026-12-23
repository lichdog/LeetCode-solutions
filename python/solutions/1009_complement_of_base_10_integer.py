"""
Bitwise complement within the number's own bit length (0 maps to 1).
Approach: XOR with an all-ones mask of the same width.
Time: O(log n). Space: O(1).
"""


class Solution:
    def bitwiseComplement(self, n: int) -> int:
        mask = 1
        while mask < n:
            mask = mask * 2 + 1
        return mask ^ n


if __name__ == "__main__":
    sol = Solution()
    assert sol.bitwiseComplement(5) == 2
    assert sol.bitwiseComplement(7) == 0
    assert sol.bitwiseComplement(10) == 5
    print("OK")
