"""
Shift s[i] forward by shifts[i] + shifts[i+1] + ... (wrapping z to a).
Approach: suffix sums of shifts modulo 26 applied per character.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def shiftingLetters(self, s: str, shifts: List[int]) -> str:
        total = 0; out = [""]*len(s)
        for i in range(len(s)-1, -1, -1):
            total = (total + shifts[i]) % 26
            out[i] = chr((ord(s[i]) - 97 + total) % 26 + 97)
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.shiftingLetters("abc", [3,5,9]) == "rpl"
    assert s.shiftingLetters("aaa", [1,2,3]) == "gfd"
    print("OK")
