"""
Number of bit positions where two integers differ.
Approach: XOR them and count the set bits.
Time: O(bits). Space: O(1).
"""


class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        return bin(x ^ y).count("1")


if __name__ == "__main__":
    sol = Solution()
    assert sol.hammingDistance(1, 4) == 2
    assert sol.hammingDistance(3, 1) == 1
    print("OK")
