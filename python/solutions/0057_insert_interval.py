"""
Insert a new interval into a sorted list of disjoint intervals,
merging overlaps, keeping the result sorted and disjoint.
Approach: copy intervals ending before the new one, absorb all that
overlap it into a widened interval, then copy the rest.
Time: O(n). Space: O(n) for the output.
"""
from typing import List


class Solution:
    def insert(self, intervals: List[List[int]],
               newInterval: List[int]) -> List[List[int]]:
        ans = []
        start, end = newInterval
        i, n = 0, len(intervals)
        while i < n and intervals[i][1] < start:
            ans.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        ans.append([start, end])
        ans.extend(intervals[i:])
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert sol.insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
                      [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    print("OK")
