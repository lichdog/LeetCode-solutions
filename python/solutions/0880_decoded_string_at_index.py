"""
A tape is built by appending letters and repeating the whole tape on
digits; find the k-th character (1-indexed) without building it.
Approach: compute the decoded length, then walk backwards undoing
repetitions and appends.
Time: O(n). Space: O(1).
"""


class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        size = 0
        for c in s:
            size = size * int(c) if c.isdigit() else size + 1
        for c in reversed(s):
            k %= size
            if k == 0 and c.isalpha():
                return c
            if c.isdigit():
                size //= int(c)
            else:
                size -= 1
        return ""


if __name__ == "__main__":
    s = Solution()
    assert s.decodeAtIndex("leet2code3", 10) == "o"
    assert s.decodeAtIndex("ha22", 5) == "h"
    assert s.decodeAtIndex("a2345678999999999999999", 1) == "a"
    print("OK")
