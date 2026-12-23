"""
Minimum bit flips in a or b so that (a OR b) equals c.
Approach: examine each bit; a 1 needed in c costs 1 if both are 0, a 0
needed costs one flip per 1 present.
Time: O(bits). Space: O(1).
"""


class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        flips = 0
        while a or b or c:
            ba, bb, bc = a & 1, b & 1, c & 1
            if bc:
                flips += 0 if (ba or bb) else 1
            else:
                flips += ba + bb
            a, b, c = a >> 1, b >> 1, c >> 1
        return flips


if __name__ == "__main__":
    s = Solution()
    assert s.minFlips(2, 6, 5) == 3
    assert s.minFlips(4, 2, 7) == 1
    assert s.minFlips(1, 2, 3) == 0
    print("OK")
