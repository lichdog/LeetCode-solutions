"""
Write a string on lines of width 100 given per-letter widths; report the
number of lines and the width used on the last line.
Approach: simulate, wrapping when a letter would overflow.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def numberOfLines(self, widths: List[int], s: str) -> List[int]:
        lines, cur = 1, 0
        for c in s:
            w = widths[ord(c)-97]
            if cur + w > 100:
                lines += 1; cur = w
            else:
                cur += w
        return [lines, cur]


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfLines([10]*26, "abcdefghijklmnopqrstuvwxyz") == [3, 60]
    assert s.numberOfLines([4]+[10]*25, "bbbcccdddaaa") == [2, 4]
    print("OK")
