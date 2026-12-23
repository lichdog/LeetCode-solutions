"""
XOR of start, start+2, start+4, ... (n terms).
Approach: fold the generated sequence.
Time: O(n). Space: O(1).
"""


class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        result = 0
        for i in range(n):
            result ^= start + 2 * i
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.xorOperation(5, 0) == 8
    assert s.xorOperation(4, 3) == 8
    print("OK")
