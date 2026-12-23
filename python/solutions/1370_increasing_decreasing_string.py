"""
Repeatedly append the smallest remaining letters ascending, then descending,
until the string is exhausted.
Approach: count letters; sweep the alphabet back and forth taking one each.
Time: O(n + alphabet * rounds). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def sortString(self, s: str) -> str:
        count = Counter(s)
        out = []
        while len(out) < len(s):
            for c in "abcdefghijklmnopqrstuvwxyz":
                if count[c]:
                    out.append(c); count[c] -= 1
            for c in "zyxwvutsrqponmlkjihgfedcba":
                if count[c]:
                    out.append(c); count[c] -= 1
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.sortString("aaaabbbbcccc") == "abccbaabccba"
    assert s.sortString("rat") == "art"
    print("OK")
