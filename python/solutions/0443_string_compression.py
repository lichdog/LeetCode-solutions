"""
Run-length compress a character array in place, returning the new length.
Approach: read runs with one pointer while a write pointer emits each
character followed by its count when above one.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def compress(self, chars: List[str]) -> int:
        write = read = 0
        while read < len(chars):
            ch = chars[read]
            count = 0
            while read < len(chars) and chars[read] == ch:
                read += 1
                count += 1
            chars[write] = ch
            write += 1
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
        return write


if __name__ == "__main__":
    sol = Solution()
    chars = ["a", "a", "b", "b", "c", "c", "c"]
    assert sol.compress(chars) == 6 and chars[:6] == list("a2b2c3")
    chars = ["a"]
    assert sol.compress(chars) == 1 and chars == ["a"]
    chars = list("abbbbbbbbbbbb")
    assert sol.compress(chars) == 4 and chars[:4] == list("ab12")
    print("OK")
