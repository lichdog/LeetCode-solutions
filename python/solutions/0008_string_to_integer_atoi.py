"""
Parse a leading signed integer from a string, clamping to the 32-bit range.
Approach: skip spaces, read an optional sign, then accumulate digits until a non-digit.
Time: O(n). Space: O(1).
"""


class Solution:
    def myAtoi(self, s: str) -> int:
        i, n = 0, len(s)
        while i < n and s[i] == " ":
            i += 1
        sign = 1
        if i < n and s[i] in "+-":
            sign = -1 if s[i] == "-" else 1
            i += 1
        val = 0
        while i < n and s[i].isdigit():
            val = val * 10 + int(s[i])
            i += 1
        val *= sign
        return max(-(2 ** 31), min(2 ** 31 - 1, val))


if __name__ == "__main__":
    sol = Solution()
    assert sol.myAtoi("42") == 42
    assert sol.myAtoi("   -42") == -42
    assert sol.myAtoi("1337c0d3") == 1337
    assert sol.myAtoi("0-1") == 0
    assert sol.myAtoi("words and 987") == 0
    print("OK")
