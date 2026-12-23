"""
Summary: Courses take a duration and must finish by a deadline; maximise how
many can be taken sequentially.
Approach: Take courses in deadline order, keeping durations in a max-heap;
whenever total time passes a deadline, drop the longest course taken.
Time: O(n log n). Space: O(n).
"""
import heapq
from typing import List


class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        heap = []
        total = 0
        for duration, deadline in sorted(courses, key=lambda c: c[1]):
            heapq.heappush(heap, -duration)
            total += duration
            if total > deadline:
                total += heapq.heappop(heap)
        return len(heap)


if __name__ == "__main__":
    s = Solution()
    assert s.scheduleCourse([[100, 200], [200, 1300], [1000, 1250],
                             [2000, 3200]]) == 3
    assert s.scheduleCourse([[1, 2]]) == 1
    assert s.scheduleCourse([[3, 2], [4, 3]]) == 0
    print("OK")
