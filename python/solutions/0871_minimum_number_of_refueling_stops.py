"""
Drive to a target, refuelling at stations; fewest stops needed, or -1.
Approach: drive as far as possible, retroactively taking the largest
fuel amounts passed (max-heap) whenever stuck.
Time: O(n log n). Space: O(n).
"""
from typing import List
import heapq


class Solution:
    def minRefuelStops(self, target: int, startFuel: int,
                       stations: List[List[int]]) -> int:
        heap = []; fuel = startFuel; stops = 0; i = 0
        stations = stations + [[target, 0]]
        for pos, amount in stations:
            while fuel < pos:
                if not heap:
                    return -1
                fuel += -heapq.heappop(heap); stops += 1
            heapq.heappush(heap, -amount)
        return stops


if __name__ == "__main__":
    s = Solution()
    assert s.minRefuelStops(100, 10,
                            [[10,60],[20,30],[30,30],[60,40]]) == 2
    assert s.minRefuelStops(1, 1, []) == 0
    assert s.minRefuelStops(100, 1, [[10,100]]) == -1
    print("OK")
