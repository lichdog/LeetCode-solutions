"""
Outline of a city skyline as (x, height) key points where it changes.
Approach: sweep building edges left to right -- starts push their
height, ends mark theirs removed -- keeping live heights in a lazy
max-heap; emit a point whenever the current maximum changes.
Time: O(n log n). Space: O(n).
"""
import heapq
from collections import Counter
from typing import List


class Solution:
    def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
        events = []
        for left, right, height in buildings:
            events.append((left, -height))
            events.append((right, height))
        events.sort()

        result = []
        heap = [0]
        removed = Counter()
        i = 0
        while i < len(events):
            x = events[i][0]
            while i < len(events) and events[i][0] == x:
                h = events[i][1]
                if h < 0:
                    heapq.heappush(heap, h)
                else:
                    removed[-h] += 1
                i += 1
            while removed[heap[0]]:
                removed[heap[0]] -= 1
                heapq.heappop(heap)
            current = -heap[0]
            if not result or result[-1][1] != current:
                result.append([x, current])
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.getSkyline(
        [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
    ) == [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
    assert sol.getSkyline([[0, 2, 3], [2, 5, 3]]) == [[0, 3], [5, 0]]
    print("OK")
