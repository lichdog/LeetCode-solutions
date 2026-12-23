"""
Absolute number of days between two YYYY-MM-DD dates.
Approach: convert each date to a day count via the proleptic calendar.
Time: O(1). Space: O(1).
"""
from datetime import date


class Solution:
    def daysBetweenDates(self, date1: str, date2: str) -> int:
        def parse(d):
            y, m, day = map(int, d.split("-"))
            return date(y, m, day).toordinal()
        return abs(parse(date1) - parse(date2))


if __name__ == "__main__":
    s = Solution()
    assert s.daysBetweenDates("2019-06-29", "2019-06-30") == 1
    assert s.daysBetweenDates("2020-01-15", "2019-12-31") == 15
    print("OK")
