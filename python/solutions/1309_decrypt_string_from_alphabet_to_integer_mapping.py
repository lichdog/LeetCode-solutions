"""
Decode digits where '1'-'9' mean 'a'-'i' and '10#'-'26#' mean 'j'-'z'.
Approach: scan left to right; a '#' two places ahead means a two-digit code.
Time: O(n). Space: O(n).
"""


class Solution:
    def freqAlphabets(self, s: str) -> str:
        out, i = [], 0
        while i < len(s):
            if i + 2 < len(s) and s[i + 2] == "#":
                out.append(chr(ord("a") + int(s[i:i + 2]) - 1))
                i += 3
            else:
                out.append(chr(ord("a") + int(s[i]) - 1))
                i += 1
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.freqAlphabets("10#11#12") == "jkab"
    assert s.freqAlphabets("1326#") == "acz"
    print("OK")
