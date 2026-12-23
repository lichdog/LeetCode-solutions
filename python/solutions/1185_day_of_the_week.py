"""
Given a day, month and year, return the English name of the weekday.
Approach: count days from a known reference date (1971-01-01 was a
Friday) using leap-year rules, then take the offset modulo 7.
Time: O(1). Space: O(1).
"""


class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        def days_before_year(y):
            y -= 1
            return y * 365 + y // 4 - y // 100 + y // 400

        lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        ordinal = days_before_year(year) + sum(lengths[:month - 1]) + day
        leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        if leap and month > 2:
            ordinal += 1
        reference = days_before_year(1971) + 1  # 1971-01-01, a Friday
        names = ["Friday", "Saturday", "Sunday", "Monday",
                 "Tuesday", "Wednesday", "Thursday"]
        return names[(ordinal - reference) % 7]


if __name__ == "__main__":
    sol = Solution()
    assert sol.dayOfTheWeek(31, 8, 2019) == "Saturday"
    assert sol.dayOfTheWeek(18, 7, 1999) == "Sunday"
    assert sol.dayOfTheWeek(15, 8, 1993) == "Sunday"
    print("OK")
