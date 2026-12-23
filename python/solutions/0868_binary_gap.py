"""
Longest distance between two consecutive 1 bits in n's binary form.
Approach: track the position of the previous set bit while shifting.
Time: O(log n). Space: O(1).
"""


class Solution:
    def binaryGap(self, n: int) -> int:
        ans = 0; prev = None; i = 0
        while n:
            if n & 1:
                if prev is not None:
                    ans = max(ans, i - prev)
                prev = i
            n >>= 1; i += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.binaryGap(22) == 2
    assert s.binaryGap(8) == 0
    assert s.binaryGap(5) == 2
    print("OK")
