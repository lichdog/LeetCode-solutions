"""
Summary: Reverse the order of the 32 bits of an unsigned integer.
Approach: Shift the result left and append the lowest remaining input bit,
32 times.
Complexity: O(1) time and space (fixed 32 bits).
"""

class Solution:
    def reverseBits(self, n: int) -> int:
        ans = 0
        for _ in range(32):
            ans = (ans << 1) | (n & 1)
            n >>= 1
        return ans

if __name__ == "__main__":
    s = Solution()
    assert s.reverseBits(43261596) == 964176192
    assert s.reverseBits(2147483644) == 1073741822
    print("OK")
