"""
Bus stops form a circle with given distances between consecutive stops;
return the shorter travel distance between start and destination.
Approach: sum the clockwise arc between the two stops and compare with
the rest of the circle.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int,
                                destination: int) -> int:
        if start > destination:
            start, destination = destination, start
        clockwise = sum(distance[start:destination])
        return min(clockwise, sum(distance) - clockwise)


if __name__ == "__main__":
    sol = Solution()
    assert sol.distanceBetweenBusStops([1, 2, 3, 4], 0, 1) == 1
    assert sol.distanceBetweenBusStops([1, 2, 3, 4], 0, 2) == 3
    assert sol.distanceBetweenBusStops([1, 2, 3, 4], 0, 3) == 4
    print("OK")
