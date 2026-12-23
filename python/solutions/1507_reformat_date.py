"""
Convert "20th Oct 2052" style dates to YYYY-MM-DD.
Approach: strip the ordinal suffix and map the month name to its number.
Time: O(1). Space: O(1).
"""


class Solution:
    def reformatDate(self, date: str) -> str:
        months = {m: i + 1 for i, m in enumerate(
            ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
             "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])}
        day, month, year = date.split()
        day = int(day[:-2])
        return f"{year}-{months[month]:02d}-{day:02d}"


if __name__ == "__main__":
    s = Solution()
    assert s.reformatDate("20th Oct 2052") == "2052-10-20"
    assert s.reformatDate("6th Jun 1933") == "1933-06-06"
    assert s.reformatDate("26th May 1960") == "1960-05-26"
    print("OK")
