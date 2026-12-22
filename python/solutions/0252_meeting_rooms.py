"""
Whether one person can attend every meeting without overlap.
Approach: sort by start time and check each meeting starts no
earlier than the previous one ends.
Time: O(n log n). Space: O(1) extra.
"""
from typing import List


class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        intervals.sort(key=lambda iv: iv[0])
        return all(intervals[i][0] >= intervals[i - 1][1]
                   for i in range(1, len(intervals)))


if __name__ == "__main__":
    sol = Solution()
    assert sol.canAttendMeetings([[0, 30], [5, 10], [15, 20]]) is False
    assert sol.canAttendMeetings([[7, 10], [2, 4]]) is True
    print("OK")
