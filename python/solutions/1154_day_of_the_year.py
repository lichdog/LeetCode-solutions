"""
Given a date string YYYY-MM-DD, return which day of its year it is.
Approach: sum the lengths of the preceding months, adding a leap day
after February in leap years, then add the day of the month.
Time: O(1). Space: O(1).
"""


class Solution:
    def dayOfYear(self, date: str) -> int:
        year, month, day = map(int, date.split("-"))
        lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        total = sum(lengths[:month - 1]) + day
        leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        if leap and month > 2:
            total += 1
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.dayOfYear("2019-01-09") == 9
    assert sol.dayOfYear("2019-02-10") == 41
    assert sol.dayOfYear("2019-03-01") == 60
    assert sol.dayOfYear("2004-03-01") == 61
    print("OK")
