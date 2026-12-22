"""
Minimum number of rooms needed to hold all meetings.
Approach: sweep start and end times separately; a meeting starting
before the earliest pending end needs a new room.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        starts = sorted(iv[0] for iv in intervals)
        ends = sorted(iv[1] for iv in intervals)
        rooms = 0
        end_idx = 0
        for start in starts:
            if start >= ends[end_idx]:
                end_idx += 1
            else:
                rooms += 1
        return rooms


if __name__ == "__main__":
    sol = Solution()
    assert sol.minMeetingRooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert sol.minMeetingRooms([[7, 10], [2, 4]]) == 1
    print("OK")
