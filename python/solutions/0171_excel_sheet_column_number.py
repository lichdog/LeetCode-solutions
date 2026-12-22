"""
1-based column number for a spreadsheet column title ("A" -> 1).
Approach: read the title as a base-26 number with digits A=1..Z=26.
Time: O(len(title)). Space: O(1).
"""


class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        result = 0
        for ch in columnTitle:
            result = result * 26 + (ord(ch) - ord("A") + 1)
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.titleToNumber("A") == 1
    assert sol.titleToNumber("AB") == 28
    assert sol.titleToNumber("ZY") == 701
    print("OK")
