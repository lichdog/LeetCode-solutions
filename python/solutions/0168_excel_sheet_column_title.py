"""
Spreadsheet column title for a 1-based column number (1 -> "A").
Approach: base-26 conversion, subtracting 1 before each digit because
there is no zero digit in this system.
Time: O(log_26 n). Space: O(log_26 n).
"""


class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        chars = []
        while columnNumber > 0:
            columnNumber -= 1
            columnNumber, rem = divmod(columnNumber, 26)
            chars.append(chr(ord("A") + rem))
        return "".join(reversed(chars))


if __name__ == "__main__":
    sol = Solution()
    assert sol.convertToTitle(1) == "A"
    assert sol.convertToTitle(28) == "AB"
    assert sol.convertToTitle(701) == "ZY"
    print("OK")
