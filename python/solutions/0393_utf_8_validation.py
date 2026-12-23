"""
Whether a byte array is a valid UTF-8 encoding.
Approach: read each leading byte's prefix to learn the sequence length, then
check the following bytes all start with the continuation pattern 10.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def validUtf8(self, data: List[int]) -> bool:
        remaining = 0
        for byte in data:
            if remaining:
                if byte >> 6 != 0b10:
                    return False
                remaining -= 1
            elif byte >> 7 == 0:
                pass
            elif byte >> 5 == 0b110:
                remaining = 1
            elif byte >> 4 == 0b1110:
                remaining = 2
            elif byte >> 3 == 0b11110:
                remaining = 3
            else:
                return False
        return remaining == 0


if __name__ == "__main__":
    sol = Solution()
    assert sol.validUtf8([197, 130, 1]) is True
    assert sol.validUtf8([235, 140, 4]) is False
    print("OK")
