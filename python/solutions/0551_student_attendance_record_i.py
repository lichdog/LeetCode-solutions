"""
Summary: Eligible if absent fewer than two days total and never late three
consecutive days.
Approach: Count absences and search for three consecutive L characters.
Time: O(n). Space: O(1).
"""


class Solution:
    def checkRecord(self, s: str) -> bool:
        return s.count("A") < 2 and "LLL" not in s


if __name__ == "__main__":
    s = Solution()
    assert s.checkRecord("PPALLP") is True
    assert s.checkRecord("PPALLL") is False
    print("OK")
