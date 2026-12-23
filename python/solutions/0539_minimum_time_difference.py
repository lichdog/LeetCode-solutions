"""
Summary: Smallest difference in minutes between any two HH:MM times in a day.
Approach: Convert to minutes, sort, compare neighbours and the wrap-around
pair across midnight.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        mins = sorted(int(t[:2]) * 60 + int(t[3:]) for t in timePoints)
        ans = mins[0] + 1440 - mins[-1]
        for a, b in zip(mins, mins[1:]):
            ans = min(ans, b - a)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findMinDifference(["23:59", "00:00"]) == 1
    assert s.findMinDifference(["00:00", "23:59", "00:00"]) == 0
    print("OK")
